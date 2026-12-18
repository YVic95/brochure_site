<template>
  <section id="intro-video" class="intro-video" aria-label="Welcome video">
    <svg class="intro-video__wave-defs" aria-hidden="true" focusable="false">
      <defs>
        <linearGradient
          id="intro-video-wave-top-gradient"
          gradientUnits="userSpaceOnUse"
          x1="0"
          y1="0"
          x2="1260"
          y2="0"
        >
          <stop offset="0.2" style="stop-color: var(--color-wave-top)" />
          <stop offset="0.45" style="stop-color: var(--color-wave-mid)" />
          <stop offset="1" style="stop-color: var(--color-wave-low)" />
        </linearGradient>
        <linearGradient
          id="intro-video-wave-bottom-gradient"
          gradientUnits="userSpaceOnUse"
          x1="0"
          y1="0"
          x2="1260"
          y2="0"
        >
          <stop offset="0.2" style="stop-color: var(--color-wave-top)" />
          <stop offset="0.45" style="stop-color: var(--color-wave-mid)" />
          <stop offset="1" style="stop-color: var(--color-wave-low)" />
        </linearGradient>
        <clipPath id="intro-video-wave-top-clip" clipPathUnits="objectBoundingBox">
          <path
            d="M 0 0.777778 C 0.173611 0.444444 0.388889 1 0.625 0.722222 C 0.798611 0.611111 0.916667 0.388889 1 0.377778 L 1 0.144444 C 0.916667 0.022222 0.798611 0.188889 0.625 0.377778 C 0.388889 0.655556 0.173611 0.111111 0 0.433333 Z"
          />
        </clipPath>
        <clipPath id="intro-video-wave-bottom-clip" clipPathUnits="objectBoundingBox">
          <path
            d="M 0 0.222222 C 0.173611 0.555556 0.388889 0 0.625 0.277778 C 0.798611 0.388889 0.916667 0.611111 1 0.622222 L 1 0.855556 C 0.916667 0.977778 0.798611 0.811111 0.625 0.622222 C 0.388889 0.344444 0.173611 0.888889 0 0.566667 Z"
          />
        </clipPath>
      </defs>
    </svg>
    <svg
      class="intro-video__wave intro-video__wave--top"
      aria-hidden="true"
      focusable="false"
      viewBox="0 0 1440 180"
      preserveAspectRatio="none"
    >
      <!-- Top edge rises to the section seam at x=1260 (88%), where the
           hero's purple wave border exits its bottom edge, so the border
           waves in and continues into this ribbon. -->
      <path
        d="M0,140 C250,80 560,180 900,130 C1150,110 1320,70 1440,68 L1440,26 C1320,4 1150,34 900,68 C560,118 250,20 0,78 Z"
        fill="url(#intro-video-wave-top-gradient)"
      />
    </svg>
    <div
      class="intro-video__wave-grain intro-video__wave-grain--top"
      aria-hidden="true"
    ></div>
    <svg
      class="intro-video__wave intro-video__wave--bottom"
      aria-hidden="true"
      focusable="false"
      viewBox="0 0 1440 180"
      preserveAspectRatio="none"
    >
      <path
        d="M0,40 C250,100 560,0 900,50 C1150,70 1320,110 1440,112 L1440,154 C1320,176 1150,146 900,112 C560,62 250,160 0,102 Z"
        fill="url(#intro-video-wave-bottom-gradient)"
      />
    </svg>
    <div
      class="intro-video__wave-grain intro-video__wave-grain--bottom"
      aria-hidden="true"
    ></div>
    <div class="intro-video__inner">
      <div class="intro-video__visual">
        <img :src="placeholderSrc" alt="Welcome video preview" />
        <span class="intro-video__play" aria-hidden="true">
          <svg
            width="29"
            height="29"
            viewBox="0 0 24 24"
            aria-hidden="true"
            focusable="false"
          >
            <path class="intro-video__play-triangle" d="M7 4l13 8-13 8z" />
          </svg>
        </span>
      </div>
      <div class="intro-video__content">
        <h2 class="intro-video__heading">
          Spanish grammar and vocabulary are the foundation.
        </h2>
        <p class="intro-video__body">
          Watch, listen, and discover how rules and patterns come together
        </p>
        <a
          class="intro-video__cta"
          href="https://www.youtube.com/@GatoLingo-platform"
          target="_blank"
          rel="noopener"
          >Watch more on YouTube</a
        >
      </div>
    </div>
  </section>
</template>

<script>
import placeholderSrc from '../assets/intro_placeholder.webp'

export default {
  name: 'IntroVideo',
  data() {
    return {
      placeholderSrc
    }
  }
}
</script>

<style scoped>
/* Desktop split (>=1024px): video left, text right, one snap screen.
   Tablet (769-1023px) compressed below; mobile (<=768px) stacked
   video-first, filling the viewport height. Single SFC throughout. */
.intro-video {
  position: relative;
  display: flex;
  /* Overlap the hero slightly so antialiasing cannot leave a hairline seam. */
  margin-top: -2px;
  height: 100vh;
  height: 100svh;
  box-sizing: border-box;
  overflow: hidden;
  scroll-snap-align: start;
  background: var(--color-white);
  font-family: var(--font-sans);
  color: var(--color-intro-body);
}

.intro-video__wave-defs {
  position: absolute;
  width: 0;
  height: 0;
}

/* Purple wave ribbons */
.intro-video__wave {
  position: absolute;
  left: 0;
  display: block;
  width: 100%;
  height: 150px;
  pointer-events: none;
}

.intro-video__wave--top {
  top: -22px;
}

.intro-video__wave--bottom {
  bottom: -22px;
}

.intro-video__wave-grain {
  position: absolute;
  left: 0;
  width: 100%;
  height: 150px;
  pointer-events: none;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E");
  background-size: 180px 180px;
  background-repeat: repeat;
}

.intro-video__wave-grain--top {
  top: -22px;
  clip-path: url(#intro-video-wave-top-clip);
}

.intro-video__wave-grain--bottom {
  bottom: -22px;
  clip-path: url(#intro-video-wave-bottom-clip);
  background-position: 0 calc(100svh - 22px);
}

.intro-video__inner {
  position: relative;
  z-index: 1;
  display: flex;
  flex: 1;
  min-height: 0;
  align-items: center;
  box-sizing: border-box;
  gap: clamp(1.5rem, 5vw, 4.5rem);
  max-width: 90rem;
  margin: 0 auto;
  padding: clamp(2.5rem, 5vw, 5rem) 7.3%;
}

.intro-video__visual {
  position: relative;
  flex: 1.25 1 0;
  min-width: 0;
  aspect-ratio: 1280 / 831;
  border-radius: 28px;
  overflow: hidden;
  box-shadow: 0 24px 60px rgba(60, 60, 100, 0.28);
}

.intro-video__visual img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Decorative only: inert span */
.intro-video__play {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  align-items: center;
  justify-content: center;
  width: 88px;
  height: 88px;
  border-radius: 50%;
  background: var(--color-white);
  box-shadow: 0 8px 24px rgba(40, 40, 70, 0.35);
}

.intro-video__play-triangle {
  fill: var(--color-intro-play-icon);
}

.intro-video__content {
  display: flex;
  flex: 1 1 0;
  flex-direction: column;
  align-items: flex-start;
  min-width: 0;
}

.intro-video__heading {
  margin: 0;
  color: var(--color-intro-heading);
  font-size: clamp(1.75rem, 1rem + 2.5vw, 3.25rem);
  font-weight: 600;
  line-height: 1.18;
}

.intro-video__body {
  margin: clamp(1rem, 1.7vw, 1.5rem) 0 0;
  max-width: 460px;
  color: var(--color-intro-body);
  font-size: clamp(1rem, 0.6rem + 1vw, 1.5rem);
  line-height: 1.5;
}

.intro-video__cta {
  display: inline-flex;
  align-self: flex-start;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  min-height: 64px;
  margin-top: clamp(1.5rem, 2vw, 2rem);
  padding: 0 56px;
  border-radius: 999px;
  background: var(--color-footer-cta);
  color: var(--color-white);
  font-size: 18px;
  font-weight: 800;
  letter-spacing: 0.5px;
  text-decoration: none;
  transition: filter 0.2s ease;
}

.intro-video__cta:hover {
  color: var(--color-white);
  filter: brightness(1.35);
}

.intro-video__cta:focus-visible {
  outline: 3px solid var(--color-footer-cta);
  outline-offset: 3px;
}

@media (min-width: 1024px) {
  .intro-video__inner {
    transform: scale(1.12);
  }
}

/* Tablet (769-1023px): compressed desktop split, PhoneTabs tablet
   precedent. Desktop (>=1024px) values above are untouched. */
@media (min-width: 769px) and (max-width: 1023px) {
  .intro-video__inner {
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: clamp(1.25rem, 3.5vw, 2.25rem);
    padding: clamp(2rem, 4vw, 3.5rem) 5%;
  }

  .intro-video__visual {
    flex: none;
    width: min(100%, clamp(18rem, calc(120svh - 500px), 45rem));
  }

  .intro-video__content {
    flex: none;
    width: min(100%, 45rem);
  }

  /* Type clamps tighten vs the base values in-range and land within
     ~2px of them at both boundaries (35.2px at 768px, 41.6px at 1024px),
     so resizing across a breakpoint shows no abrupt jump. */
  .intro-video__heading {
    font-size: clamp(1.6rem, 1.3rem + 1.85vw, 2.59rem);
  }

  .intro-video__body {
    font-size: clamp(0.95rem, 0.65rem + 0.85vw, 1.25rem);
  }

  /* Keep the Footer .cta 18px/64px type at every width; only the pill's
     horizontal padding tightens so it fits the narrower text column. */
  .intro-video__cta {
    align-self: center;
    padding: 0 clamp(1.5rem, 3vw, 2.5rem);
  }
}

@media (max-width: 768px) {
  .intro-video {
    margin-top: 0;
  }

  .intro-video__wave--top,
  .intro-video__wave-grain--top {
    top: -12px;
  }

  .intro-video__wave--bottom,
  .intro-video__wave-grain--bottom {
    bottom: -12px;
  }

  .intro-video__wave-grain--bottom {
    background-position: 0 100svh;
  }

  .intro-video__wave,
  .intro-video__wave-grain {
    height: 80px;
  }

  /* Single-column stack, video first (DOM order), centred in the
     full-viewport block: top/bottom padding (6rem > 80px ribbon) keeps
     stacked content clear of both ribbons.
     scroll-snap-align:start is inherited from the base rule. */
  .intro-video__inner {
    flex-direction: column;
    align-items: stretch;
    justify-content: center;
    gap: clamp(2.25rem, calc(5.8rem - 7.6vw), 4rem);
    padding-top: 6rem;
    padding-bottom: 6rem;
  }

  .intro-video__body {
    margin-top: clamp(1.5rem, calc(3rem - 4vw), 1.75rem);
  }

  .intro-video__visual {
    flex: none;
    width: 100%;
  }

  .intro-video__content {
    flex: none;
  }

  /* Footer .cta horizontal padding (56px) would overflow narrow columns. */
  .intro-video__cta {
    align-self: center;
    max-width: 100%;
    margin-top: clamp(1.5rem, calc(3rem - 3.125vw), 2.25rem);
    padding: 0 2rem;
  }
}

/* Let unusually short viewports grow the snap section instead of clipping
   the centered stack beneath its fixed-height ribbons. */
@media (max-width: 768px) and (max-height: 620px) {
  .intro-video {
    height: auto;
    min-height: 100svh;
  }

  .intro-video__inner {
    min-height: max-content;
  }
}

@media (min-width: 769px) and (max-width: 1023px) and (max-height: 620px) {
  .intro-video {
    height: auto;
    min-height: 660px;
  }

  .intro-video__inner {
    min-height: max-content;
  }
}

@media (prefers-reduced-motion: reduce) {
  .intro-video__cta {
    transition: none;
  }
}
</style>
