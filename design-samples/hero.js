/* The live site's hero animation (src/components/Hero.astro), shared by all
   five samples: two-video crossfade loop, scroll drift, click to shift the light.
   Each shift also sets --light (a hue) on <html> so a design can follow it. */
(function () {
  var hero = document.querySelector('[data-hero]');
  if (!hero) return;
  var layer = hero.querySelector('.hv');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function make() {
    var v = document.createElement('video');
    v.src = '../public/videos/hero-loop.mp4';
    v.muted = true;
    v.playsInline = true;
    v.preload = 'auto';
    layer.appendChild(v);
    return v;
  }
  var a = make();
  if (!still) {
    var b = make();
    b.style.opacity = 0;
    var cycle = function (cur, next) {
      var arm = function () {
        setTimeout(function () {
          next.currentTime = 0;
          next.play().catch(function () {});
          next.style.opacity = 1;
          cur.style.opacity = 0;
          setTimeout(function () { cur.pause(); cycle(next, cur); }, 1000);
        }, Math.max(0, (cur.duration - 1) * 1000));
      };
      if (cur.readyState >= 1) arm();
      else cur.addEventListener('loadedmetadata', arm, { once: true });
    };
    a.play().then(function () { cycle(a, b); }).catch(function () {});
    addEventListener('scroll', function () {
      var p = Math.min(1, Math.max(0, scrollY / (hero.offsetHeight || 1)));
      hero.style.setProperty('--drift', (p * 24).toFixed(1) + 'px');
    }, { passive: true });
  }

  hero.addEventListener('click', function (e) {
    if (e.target.closest('a, button')) return;
    var shift = Math.floor(Math.random() * 360);
    hero.style.setProperty('--wave-hue', shift + 'deg');
    hero.style.setProperty('--wave-sat', (1.2 + Math.random() * 0.6).toFixed(2));
    document.documentElement.style.setProperty('--light', (214 + shift) % 360);
  });
})();
