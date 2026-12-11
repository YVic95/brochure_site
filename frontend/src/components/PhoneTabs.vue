<template>
  <section class="phone-tabs" aria-label="Ambient games">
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
        <div class="tabs">
          <button class="tab tab--active" type="button">
            <span class="tab__title">Build words</span>
          </button>
          <button class="tab" type="button">
            <span class="tab__title">Conjugate verbs</span>
          </button>
          <button
            class="tab"
            type="button"
            role="tab"
            aria-selected="false"
            tabindex="-1"
          >
            <span class="tab__title">Match vocabulary</span>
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
        <!-- NOTE: asset names came out swapped vs spec #26 mapping
             (pond=Build words): the Build-words letters art lives in
             phone_mockup_sea.webp. Default shows the mock's T1 art;
             #29 (rotation) will map the remaining two files. -->
        <img
          class="phone"
          src="../assets/phonescreen/phone_mockup_sea.webp"
          alt="Phone showing the Build words pond game"
          loading="eager"
          fetchpriority="high"
        />
        <img
          class="preload"
          src="../assets/phonescreen/phone_mockup_garden.webp"
          alt=""
          aria-hidden="true"
          loading="eager"
          fetchpriority="low"
        />
        <img
          class="preload"
          src="../assets/phonescreen/phone_mockup_pond.webp"
          alt=""
          aria-hidden="true"
          loading="eager"
          fetchpriority="low"
        />
      </div>
    </div>
  </section>
</template>

<script>
export default {
  name: 'PhoneTabs'
}
</script>

<style scoped>
.phone-tabs {
  display: none;
}

/* Desktop only: side-by-side, hidden below 1024px per ticket. */
@media (min-width: 1024px) {
  .phone-tabs {
    position: relative;
    display: flex;
    margin: 0;
    min-height: 100vh;
    min-height: 100svh;
    box-sizing: border-box;
    overflow: hidden;
    overflow-x: clip;
    background: var(--color-white);
    font-family: var(--font-sans);
    color: var(--color-ink);
  }

  /* Diagonal wave: same paint as the hero's first wave element
     (::before) — texture + gradient — clipped by its polygon reflected
     across the seam (vertical flip), so the wave reads as the hero
     wave's mirror image and meets it at the top-right corner with 0px
     gap. Block bg stays white (no chalkboard cover here); gradient runs
     dark at the top to light at the bottom, continuing the hero's dark
     bottom-right. */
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
    cursor: default;
  }

  /* Stepped indentation, active T1 only (static, no rotation JS). */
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

  .tab__title {
    display: block;
    font-weight: 800;
    font-size: clamp(1.1rem, 1rem + 0.5vw, 1.4rem);
    line-height: 1.25;
    color: var(--color-ink);
  }

  .tab__desc {
    display: block;
    margin-top: 0.15rem;
    font-size: clamp(0.95rem, 0.85rem + 0.4vw, 1.1rem);
    line-height: 1.4;
    color: color-mix(in srgb, var(--color-ink) 72%, var(--color-wave-mid));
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

  .phone {
    width: clamp(380px, 30vw, 420px);
    height: auto;
    aspect-ratio: 800 / 1559;
    object-fit: cover;
  }

  /* Preload the other two states without affecting layout. */
  .preload {
    position: absolute;
    width: 1px;
    height: 1px;
    opacity: 0;
    pointer-events: none;
  }
}
</style>
