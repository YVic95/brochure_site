<template>
  <section
    class="phone-tabs"
    aria-label="Ambient games"
  >
    <svg class="wave-defs" aria-hidden="true" focusable="false">
      <defs>
        <clipPath id="phonetabs-cover-clip" clipPathUnits="objectBoundingBox">
          <path
            d="M .11 1 H 1 V 0 L .908 .03 L .828 .064 L .757 .103 L .695 .145 L .642 .19 L .596 .238 L .557 .288 L .523 .339 L .494 .392 L .468 .445 L .446 .499 L .425 .552 L .405 .605 L .386 .657 L .366 .706 L .344 .754 L .319 .799 L .291 .841 C .27 .87 .15 .99 .11 1 Z"
          />
        </clipPath>
      </defs>
    </svg>
    <div class="phone-tabs__inner">
      <div class="phone-tabs__content">
        <h2 class="phone-tabs__heading">
          <span class="phone-tabs__heading-dark"
            >Spanish grammar and vocabulary are the foundation.</span
          >
          <br />
          <span class="phone-tabs__heading-light">
            Our relaxing ambient games turn them into something you&rsquo;ll
            look forward to.</span
          >
        </h2>
        <div
          class="tabs"
          role="tablist"
          aria-label="Ambient games"
          @mouseenter="onMouseEnter"
          @mouseleave="onMouseLeave"
        >
          <button
            v-for="(tab, i) in tabs"
            :key="tab.id"
            ref="tabButtons"
            role="tab"
            :id="`phonetabs-tab-${i}`"
            :aria-selected="i === activeIndex ? 'true' : 'false'"
            :aria-controls="'phonetabs-panel'"
            :tabindex="i === activeIndex ? 0 : -1"
            :class="['tab', { 'tab--active': i === activeIndex }]"
            type="button"
            @click="selectTab(i)"
            @keydown="onTabKeydown($event, i)"
          >
            <span class="tab__title">{{ tab.title }}</span>
          </button>
        </div>
        <div class="more-card">
          <p class="more-card__title">And many more</p>
          <p class="more-card__desc">
            Many other games to improve your language skills!
          </p>
        </div>
      </div>
      <div class="phone-tabs__visual">
        <div
          id="phonetabs-panel"
          role="tabpanel"
          :aria-labelledby="`phonetabs-tab-${activeIndex}`"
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
    </div>
  </section>
</template>

<script>
import buildSrc from '../assets/phonescreen/phone_mockup_sea.webp'
import gardenSrc from '../assets/phonescreen/phone_mockup_garden.webp'
import matchSrc from '../assets/phonescreen/phone_mockup_pond.webp'

const ROTATE_MS = 3000

export default {
  name: 'PhoneTabs',
  data() {
    return {
      activeIndex: 0,
      timerId: null,
      motionQuery: null,
      prefersReducedMotion: false,
      isHoverPaused: false,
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
      return !this.prefersReducedMotion && !this.isHoverPaused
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
      this.isHoverPaused = true
      this.stopAuto()
    },
    onMouseLeave() {
      this.isHoverPaused = false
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
.phone-tabs {
  display: none;
}

/* Tablet + desktop: side-by-side, hidden below 769px per ticket.
   Tablet (769–1023) gets compressed overrides in the block below;
   desktop (>=1024) keeps the values defined here. */
@media (min-width: 769px) {
  .phone-tabs {
    position: relative;
    display: flex;
    margin: 0;
    height: 100vh;
    height: 100svh;
    box-sizing: border-box;
    overflow: hidden;
    overflow-x: clip;
    scroll-snap-align: start;
    background: var(--color-white);
    font-family: var(--font-sans);
    color: var(--color-ink);
  }

  .phone-tabs::before {
    content: "";
    position: absolute;
    inset: 0;
    z-index: 0;
    background-color: var(--color-wave-low);
    background-image:
      url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E"),
      linear-gradient(0deg, var(--color-wave-top) 20%, var(--color-wave-mid) 45%, var(--color-wave-low) 100%);
    background-size: 180px 180px, 100% 100%;
    background-repeat: repeat, no-repeat;
    clip-path: polygon(
      0% 100%,
      100% 100%,
      100% 0%,
      97.8% -3.1%,
      88.5% -0.3%,
      80.3% 3%,
      73.2% 6.7%,
      66.9% 10.8%,
      61.5% 15.2%,
      56.8% 19.8%,
      52.8% 24.6%,
      49.3% 29.7%,
      46.2% 34.8%,
      43.6% 40%,
      41.2% 45.2%,
      39% 50.4%,
      37% 55.5%,
      34.9% 60.5%,
      32.8% 65.4%,
      30.5% 70%,
      28% 74.3%,
      25.1% 78.4%,
      21.7% 82.1%,
      17.8% 85.3%,
      13.4% 88.1%,
      8.2% 90.5%,
      2.2% 92.2%,
      -4.7% 93.4%
    );
  }

  .wave-defs {
    position: absolute;
    width: 0;
    height: 0;
  }

  /* White cover: same mechanism as the hero's chalkboard ::after — it
     hides the biggest part of the purple ::before, leaving only the
     diagonal sliver visible. Clip is the hero chalkboard clip reflected
     across the seam (vertical flip), matching the reflected ::before. */
  .phone-tabs::after {
    content: "";
    position: absolute;
    inset: 0;
    z-index: 0;
    background: var(--color-white);
    clip-path: url(#phonetabs-cover-clip);
  }

  .phone-tabs__inner {
    position: relative;
    z-index: 1;
    display: grid;
    flex: 1;
    min-height: 0;
    grid-template-columns: minmax(0, 1.05fr) minmax(0, 0.95fr);
    align-items: center;
    align-content: center;
    box-sizing: border-box;
    gap: clamp(2rem, 4vw, 4rem);
    max-width: 90rem;
    margin: 0 auto;
    padding: clamp(3rem, 5vw, 5rem) 7.3% clamp(4rem, 6vw, 6rem);
  }

  .phone-tabs__heading {
    margin: 0;
    max-width: 36rem;
    font-weight: 800;
    font-size: clamp(1.9rem, 1.2rem + 1.8vw, 2.9rem);
    line-height: 1.18;
    text-wrap: balance;
  }

  .phone-tabs__heading-dark {
    color: var(--color-ink);
  }

  .phone-tabs__heading-light {
    color: var(--color-wave-mid);
    font-weight: 600;
  }

  .tabs {
    display: flex;
    flex-direction: column;
    gap: clamp(0.75rem, 1.2vw, 1.25rem);
    margin-top: clamp(1.75rem, 2.5vw, 2.75rem);
  }

  .tab {
    display: block;
    width: 100%;
    max-width: 30rem;
    padding: 1rem 1.75rem;
    border: 0;
    border-radius: 1.25rem;
    background: transparent;
    font: inherit;
    text-align: left;
    cursor: pointer;
  }

  /* Stepped indentation per mock offsets; active pill keeps its step. */
  .tab:nth-child(1) {
    margin-left: 0;
  }

  .tab:nth-child(2) {
    margin-left: clamp(1.5rem, 3vw, 3.25rem);
  }

  .tab:nth-child(3) {
    margin-left: clamp(3rem, 6vw, 6.5rem);
  }

  .tab--active {
    background: color-mix(
      in srgb,
      var(--color-lavender) 18%,
      var(--color-white)
    );
  }

  .tab:focus-visible {
    outline: 3px solid var(--color-lavender);
    outline-offset: 3px;
  }

  .tab__title {
    display: block;
    font-weight: 800;
    font-size: clamp(1.1rem, 1rem + 0.5vw, 1.4rem);
    line-height: 1.25;
    color: var(--color-ink);
  }

  .more-card {
    max-width: 30rem;
    margin-top: clamp(0.75rem, 1.2vw, 1.25rem);
    margin-left: clamp(4rem, 8vw, 8.5rem);
    padding: 1rem 1.75rem;
    border: 2px dashed
      color-mix(in srgb, var(--color-lavender) 55%, var(--color-white));
    border-radius: 1.25rem;
    background: var(--color-white);
  }

  .more-card__title {
    margin: 0;
    font-weight: 800;
    font-size: clamp(1.1rem, 1rem + 0.5vw, 1.4rem);
    line-height: 1.25;
    color: var(--color-ink);
  }

  .more-card__desc {
    margin: 0.15rem 0 0;
    font-size: clamp(0.95rem, 0.85rem + 0.4vw, 1.1rem);
    line-height: 1.4;
    color: color-mix(in srgb, var(--color-ink) 72%, var(--color-wave-mid));
  }

  .phone-tabs__visual {
    display: flex;
    justify-content: center;
  }

  /* Stacked screens: fixed box (no layout shift), cross-fade 300ms.
     Height-driven so the block stays exactly one viewport tall. */
  .phone-stack {
    position: relative;
    height: min(80vh, 780px);
    height: min(80svh, 780px);
    aspect-ratio: 800 / 1559;
    max-width: 100%;
  }

  .phone {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0;
    transition: opacity 300ms ease;
  }

  .phone.is-active {
    opacity: 1;
  }
}

@media (min-width: 769px) and (max-width: 1023px) {
  /* Compressed tablet variant (issue #35): same 2-col grid, wave + cover
     clip inherited from above; only sizes tighten so 769–1023 fits with
     no horizontal scroll. Desktop (>=1024) untouched. */
  .phone-tabs__inner {
    gap: clamp(1.25rem, 3vw, 2.5rem);
    padding: clamp(2rem, 4vw, 3.5rem) 5% clamp(2.5rem, 4vw, 4rem);
  }

  .phone-tabs__content,
  .phone-tabs__visual {
    min-width: 0;
  }

  .phone-tabs__heading {
    font-size: clamp(1.6rem, 1.1rem + 1.5vw, 2.3rem);
  }

  .tabs {
    gap: clamp(0.6rem, 1vw, 0.9rem);
    margin-top: clamp(1.25rem, 2vw, 2rem);
  }

  .tab {
    min-height: 44px;
    padding: 0.875rem 1.25rem;
  }

  /* Halved stepped indents vs desktop. */
  .tab:nth-child(2) {
    margin-left: clamp(0.75rem, 1.5vw, 1.625rem);
  }

  .tab:nth-child(3) {
    margin-left: clamp(1.5rem, 3vw, 3.25rem);
  }

  .more-card {
    margin-left: clamp(2rem, 4vw, 4.25rem);
    padding: 0.875rem 1.25rem;
  }

  /* Compressed visual: same aspect, fixed box (no layout shift), 300ms fade inherited. */
  .phone-stack {
    height: min(68vh, 600px);
    height: min(68svh, 600px);
  }
}

@media (min-width: 769px) and (prefers-reduced-motion: reduce) {
  .phone {
    transition: none;
  }
}
</style>
