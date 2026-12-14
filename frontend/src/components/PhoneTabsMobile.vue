<template>
  <section
    id="play-and-learn"
    class="phone-tabs-mobile"
    aria-label="Play and Learn"
  >
    <div class="phone-tabs-mobile__inner">
      <h2 class="phone-tabs-mobile__heading">
        <span class="phone-tabs-mobile__heading-dark"
          >Spanish grammar and vocabulary are the foundation.</span
        >
        <br />
        <span class="phone-tabs-mobile__heading-light">
          Our relaxing ambient games turn them into something you&rsquo;ll
          look forward to.</span
        >
      </h2>
      <div
        class="pills"
        role="tablist"
        aria-label="Ambient games"
        @mouseenter="onMouseEnter"
        @mouseleave="onMouseLeave"
        @touchstart.passive="onTouchStart"
        @touchend.passive="onTouchEnd"
        @touchcancel.passive="onTouchEnd"
      >
        <button
          v-for="(tab, i) in tabs"
          :key="tab.id"
          ref="tabButtons"
          role="tab"
          :id="`phonetabs-mobile-tab-${i}`"
          :aria-selected="i === activeIndex ? 'true' : 'false'"
          :aria-controls="'phonetabs-mobile-panel'"
          :tabindex="i === activeIndex ? 0 : -1"
          :class="['pill', { 'pill--active': i === activeIndex }]"
          type="button"
          @click="selectTab(i)"
          @keydown="onTabKeydown($event, i)"
        >
          <span class="pill__title">{{ tab.title }}</span>
        </button>
      </div>
      <div class="phone-tabs-mobile__visual">
        <div
          id="phonetabs-mobile-panel"
          role="tabpanel"
          :aria-labelledby="`phonetabs-mobile-tab-${activeIndex}`"
          class="phone-stack"
        >
          <img
            v-for="(tab, i) in tabs"
            :key="tab.id"
            :src="tab.src"
            :alt="i === activeIndex ? tab.alt : ''"
            :aria-hidden="i === activeIndex ? 'false' : 'true'"
            :class="['phone', { 'is-active': i === activeIndex }]"
            loading="eager"
            :fetchpriority="i === 0 ? 'high' : 'low'"
            draggable="false"
          />
        </div>
      </div>
      <div class="more-card">
        <p class="more-card__title">And many more</p>
        <p class="more-card__desc">
          Many other games to improve your language skills!
        </p>
      </div>
    </div>
  </section>
</template>

<script>
import buildSrc from '../assets/phonescreen/phone_mockup_sea.webp'
import gardenSrc from '../assets/phonescreen/phone_mockup_garden.webp'
import matchSrc from '../assets/phonescreen/phone_mockup_pond.webp'

const ROTATE_MS = 3000

export default {
  name: 'PhoneTabsMobile',
  data() {
    return {
      activeIndex: 0,
      timerId: null,
      motionQuery: null,
      prefersReducedMotion: false,
      isHoverPaused: false,
      isTouchPaused: false,
      lastTouchTime: 0,
      tabs: [
        { id: 'build', title: 'Build words', src: buildSrc, alt: 'Build words game in pond' },
        { id: 'conjugate', title: 'Conjugate verbs', src: gardenSrc, alt: 'Conjugate verbs rose garden' },
        { id: 'match', title: 'Match vocabulary', src: matchSrc, alt: 'Match vocabulary lilies' }
      ]
    }
  },
  mounted() {
    if (typeof window !== 'undefined' && typeof window.matchMedia === 'function') {
      this.motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)')
      this.prefersReducedMotion = this.motionQuery.matches
      if (typeof this.motionQuery.addEventListener === 'function') {
        this.motionQuery.addEventListener('change', this.onMotionChange)
      } else if (typeof this.motionQuery.addListener === 'function') {
        this.motionQuery.addListener(this.onMotionChange)
      }
    }
    this.startAuto()
  },
  beforeUnmount() {
    this.stopAuto()
    if (this.motionQuery) {
      if (typeof this.motionQuery.removeEventListener === 'function') {
        this.motionQuery.removeEventListener('change', this.onMotionChange)
      } else if (typeof this.motionQuery.removeListener === 'function') {
        this.motionQuery.removeListener(this.onMotionChange)
      }
    }
  },
  methods: {
    onMotionChange(event) {
      this.prefersReducedMotion = event.matches
      if (this.prefersReducedMotion) {
        this.stopAuto()
      } else {
        this.startAuto()
      }
    },
    shouldAnimate() {
      return !this.prefersReducedMotion && !this.isHoverPaused && !this.isTouchPaused
    },
    startAuto() {
      this.stopAuto()
      if (!this.shouldAnimate()) return
      if (typeof window === 'undefined') return
      this.timerId = window.setInterval(() => {
        this.activeIndex = (this.activeIndex + 1) % this.tabs.length
      }, ROTATE_MS)
    },
    stopAuto() {
      if (this.timerId !== null) {
        clearInterval(this.timerId)
        this.timerId = null
      }
    },
    onMouseEnter() {
      if (Date.now() - this.lastTouchTime < 800) return
      this.isHoverPaused = true
      this.stopAuto()
    },
    onMouseLeave() {
      this.isHoverPaused = false
      this.startAuto()
    },
    onTouchStart() {
      this.lastTouchTime = Date.now()
      this.isTouchPaused = true
      this.stopAuto()
    },
    onTouchEnd() {
      this.isTouchPaused = false
      this.startAuto()
    },
    selectTab(i) {
      this.activeIndex = i
      // Manual selection restarts the 3s cadence from now.
      this.startAuto()
    },
    focusTab(i) {
      const btns = this.$refs.tabButtons
      const el = Array.isArray(btns) ? btns[i] : null
      if (el && typeof el.focus === 'function') el.focus()
    },
    onTabKeydown(event, i) {
      const last = this.tabs.length - 1
      let next = null
      if (event.key === 'ArrowRight' || event.key === 'ArrowDown') next = i === last ? 0 : i + 1
      else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') next = i === 0 ? last : i - 1
      else if (event.key === 'Home') next = 0
      else if (event.key === 'End') next = last
      if (next !== null) {
        event.preventDefault()
        this.selectTab(next)
        this.focusTab(next)
      }
    },
  }
}
</script>

<style scoped>
.phone-tabs-mobile {
  display: none;
}

/* Phones only: stacked layout directly below the hero. Tablet/desktop untouched. */
@media (max-width: 768px) {
  .phone-tabs-mobile {
    display: block;
    box-sizing: border-box;
    max-width: 100%;
    overflow-x: clip;
    scroll-snap-align: start;
    background: color-mix(in srgb, var(--color-lavender) 15%, var(--color-white));
    font-family: var(--font-sans);
    color: var(--color-ink);
  }

  .phone-tabs-mobile__inner {
    display: flex;
    flex-direction: column;
    gap: 2rem;
    box-sizing: border-box;
    max-width: 100%;
    padding: 2.5rem 24px 3rem;
  }

  .phone-tabs-mobile__heading {
    margin: 0;
    text-align: left;
    font-weight: 800;
    font-size: clamp(1.6rem, 1.2rem + 3.4vw, 2rem);
    line-height: 1.2;
    text-wrap: balance;
  }

  .phone-tabs-mobile__heading-dark {
    color: var(--color-ink);
  }

  .phone-tabs-mobile__heading-light {
    color: var(--color-wave-mid);
    font-weight: 600;
  }

  .pills {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.75rem;
  }

  .pill {
    padding: 0.7rem 1.4rem;
    border: 1.5px solid color-mix(in srgb, var(--color-lavender) 55%, var(--color-white));
    border-radius: 999px;
    background: var(--color-white);
    font: inherit;
    cursor: pointer;
  }

  .pill--active {
    border-color: var(--color-lavender);
    background: var(--color-lavender);
  }

  .pill:focus-visible {
    outline: 3px solid var(--color-lavender);
    outline-offset: 3px;
  }

  .pill__title {
    display: block;
    font-weight: 800;
    font-size: 1rem;
    line-height: 1.25;
    color: var(--color-ink);
    white-space: nowrap;
  }

  .phone-tabs-mobile__visual {
    display: flex;
    justify-content: center;
  }

  /* Stacked screens: fixed box (no layout shift), cross-fade 300ms. */
  .phone-stack {
    position: relative;
    width: min(240px, 68vw);
    aspect-ratio: 800 / 1559;
    max-width: 100%;
    filter: drop-shadow(0 18px 32px rgba(46, 46, 58, 0.28));
  }

  .phone {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 1.75rem;
    opacity: 0;
    transition: opacity 300ms ease;
  }

  .phone.is-active {
    opacity: 1;
  }

  .more-card {
    padding: 1rem 1.5rem;
    border: 2px dashed
      color-mix(in srgb, var(--color-lavender) 55%, var(--color-white));
    border-radius: 1.25rem;
    background: var(--color-white);
  }

  .more-card__title {
    margin: 0;
    font-weight: 800;
    font-size: 1.1rem;
    line-height: 1.25;
    color: var(--color-ink);
  }

  .more-card__desc {
    margin: 0.15rem 0 0;
    font-size: 0.95rem;
    line-height: 1.4;
    color: color-mix(in srgb, var(--color-ink) 72%, var(--color-wave-mid));
  }
}

/* Very small phones (360px): tighten pills so the 2+1 wrap holds. */
@media (max-width: 380px) {
  .pill {
    padding: 0.6rem 1rem;
  }

  .pill__title {
    font-size: 0.9rem;
  }
}

@media (max-width: 768px) and (prefers-reduced-motion: reduce) {
  .phone {
    transition: none;
  }
}
</style>
