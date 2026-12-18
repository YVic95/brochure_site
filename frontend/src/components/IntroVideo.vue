<template>
  <section class="intro-video" aria-label="Welcome video">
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
   Tablet/mobile stacking lands in ticket 4; wave ribbons (ticket 3)
   layer in absolutely against this relative section, below __inner. */
.intro-video {
  position: relative;
  display: flex;
  height: 100vh;
  height: 100svh;
  box-sizing: border-box;
  overflow: hidden;
  scroll-snap-align: start;
  background: var(--color-white);
  font-family: var(--font-sans);
  color: var(--color-intro-body);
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
</style>
