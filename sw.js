// Guarda la app en el celular para que funcione sin internet.
// La página se busca primero en internet (así las versiones nuevas llegan enseguida)
// y, si no hay conexión, se usa la copia guardada.
const CACHE = "siete-v43";
const FILES = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "icon-maskable-512.png", "apple-touch-icon.png", "fig3d.js?v=20", "male.bin?v=4"].concat("armcircles bike birddog boxing bridge bulgarian burpee butt calf catcow childpose climb cobra crunch curtsy deadbug dips flutter glutekick hamstring hollow inchworm inclinepush jj jumprope kneepush knees lathop legs lunge march pike plank plankup push pushrot quad reach revcrunch revlunge russian sbridge shouldertap side sideleg sidelunge sideplankdip skater sldl sq_hold squat squatjump starjump stepup sumo superman toetouch tuckjump vup wall sitstand seatmarch kneeext seatarms wallpush chairleg chaircalf onefoot tandem".split(" ").map(k => "mini/" + k + ".webp?v=2"));

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const isPage = req.mode === "navigate" || req.url.endsWith("/index.html") || req.url.endsWith("/siete/");
  if (isPage) {
    e.respondWith(
      fetch(req, { cache: "no-store" }).then(res => {
        if (res.ok && !req.url.includes("3d.html")) { const copy = res.clone(); caches.open(CACHE).then(c => c.put("index.html", copy)); }
        return res;
      }).catch(() => caches.match("index.html"))
    );
    return;
  }
  e.respondWith(
    caches.match(req).then(hit => hit || fetch(req).then(res => {
      if (res.ok && (req.url.startsWith(self.location.origin) || req.url.includes("fonts.g"))) {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(req, copy));
      }
      return res;
    }).catch(() => caches.match("index.html")))
  );
});
