<template>
  <section class="waiting-list" aria-label="Waiting list">
    <a class="cta" href="#">Waiting List</a>
  </section>
  <footer class="footer">
    <svg
      class="wave"
      aria-hidden="true"
      focusable="false"
      viewBox="0 0 1280 100"
      preserveAspectRatio="none"
    >
      <defs>
        <linearGradient id="footer-wave-back" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="100">
          <stop offset="0" style="stop-color: var(--color-wave-top)" />
          <stop offset="1" style="stop-color: var(--color-wave-mid)" />
        </linearGradient>
        <linearGradient id="footer-wave-front" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="100">
          <stop offset="0" style="stop-color: var(--color-wave-mid)" />
          <stop offset="1" style="stop-color: var(--color-wave-low)" />
        </linearGradient>
        <clipPath id="footer-wave-back-clip" clipPathUnits="objectBoundingBox">
          <!-- Even-odd: back path minus front path, so back grain only
               lands on the visible back strip (no double grain on front). -->
          <path
            clip-rule="evenodd"
            d="M0 .7C.203125 1 .328125 .1 .546875 .25S.859375 .8 1 .2V1H0Z M0 .92C.203125 1.22 .328125 .34 .546875 .49S.859375 1.02 1 .44V1H0Z"
          />
        </clipPath>
        <clipPath id="footer-wave-front-clip" clipPathUnits="objectBoundingBox">
          <path d="M0 .92C.203125 1.22 .328125 .34 .546875 .49S.859375 1.02 1 .44V1H0Z" />
        </clipPath>
      </defs>
      <path
        d="M0 70C260 100 420 10 700 25S1100 80 1280 20V100H0Z"
        fill="url(#footer-wave-back)"
      />
      <path
        d="M0 92C260 122 420 34 700 49S1100 102 1280 44V100H0Z"
        fill="url(#footer-wave-front)"
      />
    </svg>
    <div class="wave-grain wave-grain-back" aria-hidden="true"></div>
    <div class="wave-grain wave-grain-front" aria-hidden="true"></div>
    <div class="footer-body">
      <div class="footer-top">
        <div class="brand">
          <p class="wordmark">GatoLingo</p>
          <p class="tagline">Learn Spanish with Doña Gata.</p>
        </div>
        <nav class="footer-nav" aria-label="Footer">
          <a href="#">About us</a>
          <a href="#">Clients</a>
          <a href="#">Privacy Policy</a>
        </nav>
        <div class="socials">
          <a href="#" aria-label="Instagram" class="social">
            <svg
              aria-hidden="true"
              focusable="false"
              width="22"
              height="22"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="1.8"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <rect x="3" y="3" width="18" height="18" rx="5" />
              <circle cx="12" cy="12" r="4" />
              <circle cx="17" cy="7" r=".6" />
            </svg>
          </a>
          <a href="#" aria-label="YouTube" class="social">
            <svg
              aria-hidden="true"
              focusable="false"
              width="22"
              height="22"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="1.8"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <rect x="2" y="5" width="20" height="14" rx="4" />
              <path d="M10 9l5 3-5 3z" />
            </svg>
          </a>
          <a href="#" aria-label="TikTok" class="social">
            <svg
              aria-hidden="true"
              focusable="false"
              width="22"
              height="22"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="1.8"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <path d="M14 4v11a4 4 0 1 1-4-4M14 4c.5 3 2.500 4.500 5 5" />
            </svg>
          </a>
        </div>
      </div>
      <div class="bottom-bar">
        <span>© 2026 GatoLingo</span>
        <a href="mailto:gatolingoplatform@gmail.com">gatolingoplatform@gmail.com</a>
      </div>
    </div>
  </footer>
</template>

<script>
export default {
  name: 'Footer'
}
</script>

<style scoped>
.waiting-list {
  display: flex;
  justify-content: center;
  padding: 64px 24px 24px;
  background: var(--color-white);
  font-family: var(--font-sans);
}

.cta {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  min-height: 64px;
  padding: 0 56px;
  border-radius: 999px;
  background: var(--color-footer-cta);
  color: var(--color-white);
  font-size: 18px;
  font-weight: 800;
  letter-spacing: .5px;
  text-decoration: none;
  transition: filter .2s ease;
}

.cta:hover {
  color: var(--color-white);
  filter: brightness(1.35);
}

.cta:focus-visible {
  outline: 3px solid var(--color-footer-cta);
  outline-offset: 3px;
}

.footer {
  --footer-wave-h: clamp(56px, 7.8vw, 100px);
  position: relative;
  background: var(--color-white);
  color: var(--color-white);
  font-family: var(--font-sans);
}

.wave {
  display: block;
  width: 100%;
  height: var(--footer-wave-h);
  /* Overlap the body by 1px so no subpixel hairline of the white footer
     background can show between the wave's bottom edge and the body. */
  margin-bottom: -1px;
}

/* Standard grain clipped to each wave layer (same technique as Hero).
   Both tiles start at the footer top, so the grain phase is continuous
   across the back/front boundary. */
.wave-grain {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: var(--footer-wave-h);
  pointer-events: none;
  background-image:
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E");
  background-size: 180px 180px;
  background-repeat: repeat;
}

.wave-grain-back {
  clip-path: url(#footer-wave-back-clip);
}

.wave-grain-front {
  clip-path: url(#footer-wave-front-clip);
}

/* The front gradient completes at wave-low at the wave's bottom edge, so
   the body holds wave-low from its top: same colour at the seam, and the
   agreed text colours keep WCAG AA contrast on it. The grain tile is
   shifted up by the wave height (minus the 1px overlap) so the same
   tile continues seamlessly. */
.footer-body {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 32px;
  padding: 24px 7% 32px;
  color: var(--color-white);
  background-color: var(--color-wave-low);
  background-image:
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E"),
    linear-gradient(180deg, var(--color-wave-low) 0%, var(--color-wave-low) 100%);
  background-size: 180px 180px, 100% 100%;
  background-repeat: repeat, no-repeat;
  background-position: 0 calc(1px - var(--footer-wave-h)), 0 0;
}

.footer-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 32px;
}

.brand {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.wordmark {
  margin: 0;
  font-size: 24px;
  font-weight: 800;
  letter-spacing: 2px;
}

.tagline {
  margin: 0;
  font-size: 17px;
  color: var(--color-footer-tagline);
}

.footer-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 32px;
  font-size: 16px;
  font-weight: 700;
}

.footer-nav a,
.bottom-bar a {
  color: inherit;
  text-decoration: none;
  transition: color .2s ease;
}

.footer-nav a:hover,
.bottom-bar a:hover {
  color: var(--color-footer-tagline);
}

.footer-nav a:focus-visible,
.social:focus-visible,
.bottom-bar a:focus-visible {
  outline: 3px solid var(--color-footer-tagline);
  outline-offset: 3px;
}

.socials {
  display: flex;
  gap: 12px;
}

.social {
  display: flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  width: 48px;
  height: 48px;
  border: 1px solid var(--color-footer-social-border);
  border-radius: 50%;
  color: var(--color-white);
  text-decoration: none;
  transition: color .2s ease;
}

.social:hover {
  color: var(--color-footer-tagline);
}

.social svg {
  display: block;
}

.bottom-bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 12px;
  border-top: 1px solid var(--color-footer-divider);
  padding-top: 20px;
  font-size: 14px;
  color: var(--color-footer-bottom-text);
}

@media (max-width: 768px) {
  .footer-top {
    flex-direction: column;
    justify-content: center;
    text-align: center;
  }

  .brand {
    align-items: center;
  }

  .footer-nav {
    justify-content: center;
  }

  .socials {
    justify-content: center;
  }

  .bottom-bar {
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
  }
}
</style>
