<template>
  <section class="hero">
    <div class="hero-copy">
      <p class="greeting">Welcome</p>
      <h1 class="title">Do&ntilde;a Gata,</h1>
      <p class="subtitle">
        teacher that will teach you Spanish in the way you have never imagined!
      </p>
      <a href="#" class="cta">START LEARNING SPANISH</a>
    </div>
    <img class="hero-cat" src="../assets/cat.png" alt="Black cat sitting" />
  </section>
</template>

<script>
export default {
  name: 'Hero'
}
</script>

<style scoped>
.hero {
  position: relative;
  overflow: hidden;
  flex: 1;
  min-height: 0;
  background: var(--color-white);
}

@media (min-width: 769px) {
  .hero {
    /* Pull 1px under the navbar (which stacks above) so the purple
       wave-border underlaps the header with zero seam. Desktop only. */
    z-index: 0;
    margin-top: -1px;
  }
}

/* Purple wave border: offset layer behind chalk, same S-curve shifted
   toward the white side so ~24-48px peeks out along the diagonal. */
.hero::before {
  content: "";
  position: absolute;
  /* Extend 2px above the hero box (3px under the navbar with the
     -1px pull-up) to guarantee the purple underlaps the header. */
  inset: -2px 0 0 0;
  z-index: 0;
  background-color: var(--color-wave-low);
  background-image:
    /* dense matte sandpaper grain (tileable inline noise, no asset) */
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E"),
    linear-gradient(180deg, var(--color-wave-top) 0%, var(--color-wave-mid) 45%, var(--color-wave-low) 100%);
  background-size: 180px 180px, 100% 100%;
  background-repeat: repeat, no-repeat;
  clip-path: polygon(
    0% 0%,
    100% 0%,
    100% 100%,
    97.8% 103.1%,
    88.5% 100.3%,
    80.3% 97%,
    73.2% 93.3%,
    66.9% 89.2%,
    61.5% 84.8%,
    56.8% 80.2%,
    52.8% 75.4%,
    49.3% 70.3%,
    46.2% 65.2%,
    43.6% 60%,
    41.2% 54.8%,
    39% 49.6%,
    37% 44.5%,
    34.9% 39.5%,
    32.8% 34.6%,
    30.5% 30%,
    28% 25.7%,
    25.1% 21.6%,
    21.7% 17.9%,
    17.8% 14.7%,
    13.4% 11.9%,
    8.2% 9.5%,
    2.2% 7.8%,
    /* Throat: dive down-left in px so the purple covers the left edge
       to ~80px below the header at all hero heights (overlaps the
       chalk throat, no white gap, ~60-80px visible thickness). */
    -32px 84px
  );
}

/* Chalkboard wave: teal + tileable texture only, S-curve diagonal.
   Desktop top is a curved throat (left edge ~66px below header,
   curving to ~10px at the right) so only purple touches the header;
   the S-curve still runs left-top -> right-bottom. */
.hero::after {
  content: "";
  position: absolute;
  inset: 0;
  z-index: 0;
  background-color: var(--color-chalkboard);
  background-image:
    linear-gradient(
      color-mix(in srgb, var(--color-chalkboard) 82%, transparent),
      color-mix(in srgb, var(--color-chalkboard) 82%, transparent)
    ),
    url('../assets/chalkboard-texture.png');
  background-size: 512px 512px;
  background-repeat: repeat;
  clip-path: polygon(
    /* Curved throat: no flat full-width chalk strip. Top edge curves
       from ~66px below the header at the left edge to ~10px at the
       right, so only the purple border touches the header — ~60-80px
       thick at the left junction, tapering down the S-curve. */
    0 66px,
    30% 34px,
    60% 18px,
    100% 10px,
    100% 100%,
    90.8% 97%,
    82.8% 93.6%,
    75.7% 89.7%,
    69.5% 85.5%,
    64.2% 81%,
    59.6% 76.2%,
    55.7% 71.2%,
    52.3% 66.1%,
    49.4% 60.8%,
    46.8% 55.5%,
    44.6% 50.1%,
    42.5% 44.8%,
    40.5% 39.5%,
    38.6% 34.3%,
    36.6% 29.4%,
    34.4% 24.6%,
    31.9% 20.1%,
    29.1% 15.9%,
    25.9% 12.1%,
    22.1% 8.7%,
    17.8% 5.7%,
    12.7% 3.2%,
    6.8% 1.3%,
    /* Throat curve back to the left edge: chalk sits below purple
       (white wedge clears the header, no white gap in the border). */
    40px 28px,
    16px 48px,
    0 66px
  );
}

.hero-copy {
  position: relative;
  z-index: 2;
  /* Width tracks the %-scaled wave (same relative hug at every width,
     capped at the 1440px values); the top offset is fixed so the copy
     sits at the same height in the wedge, with an svh cap so squat
     viewports push it down into the wider part of the wedge. */
  max-width: 30rem;
  max-width: min(30rem, 33vw);
  padding: 20.5% 0 0 7.3%;
  padding-top: min(18.5rem, 34svh);
}

.greeting {
  margin: 0;
  font-size: 3rem;
  font-weight: 600;
  line-height: 1.1;
  color: var(--color-lavender);
}

.title {
  margin: 0 0 1.25rem;
  font-size: 5.5rem;
  font-weight: 800;
  line-height: 1.02;
  color: var(--color-ink);
}

.subtitle {
  margin: 0 0 2.25rem;
  font-size: 1.9rem;
  font-weight: 500;
  line-height: 1.35;
  color: var(--color-ink);
}

.cta {
  display: inline-block;
  padding: 1.1rem 2.6rem;
  border-radius: 999px;
  background: var(--color-chalkboard);
  color: var(--color-white);
  font-size: 1.05rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-decoration: none;
  white-space: nowrap;
}

.cta:hover {
  filter: brightness(0.94);
}

.hero-cat {
  position: absolute;
  z-index: 1;
  left: 45.8%;
  top: 37.5%;
  height: 64.7%;
  width: auto;
  object-fit: contain;
}

@media (max-width: 1100px) {
  .greeting {
    font-size: 2.25rem;
  }

  .title {
    font-size: 4.25rem;
  }

  .subtitle {
    font-size: 1.5rem;
  }

  /* Shrink the nowrap pill so it stays inside the vw-capped column. */
  .cta {
    padding: 1rem 2rem;
    font-size: 0.95rem;
  }
}

@media (max-width: 768px) {
  .hero {
    height: auto;
    min-height: 0;
    display: flex;
    flex-direction: column;
    /* Reveal the flat chalk band above the card: content starts at the
       band's bottom edge, card pulled 3rem up over it (stacked overlap).
       Without this the card sits at y=0 and hides the band entirely.
       --band is the single source for the flat-band geometry below. */
    --band: 326px;
    padding-top: 326px;
    padding-top: var(--band);
  }

  /* Mobile: no diagonal — flat chalk band with purple border underneath. */
  .hero::before {
    inset: 0 0 auto 0;
    height: 360px;
    height: calc(var(--band) + 34px);
    clip-path: none;
  }

  .hero::after {
    inset: 0 0 auto 0;
    height: 326px;
    height: var(--band);
    clip-path: none;
  }

  .hero-copy {
    max-width: none;
    margin: -3rem 1rem 0;
    padding: 2.5rem 1.5rem;
    background: var(--color-white);
    border-radius: 1.25rem;
    box-shadow: 0 0.5rem 2rem rgba(0, 0, 0, 0.35);
  }

  .greeting {
    font-size: 1.9rem;
  }

  .title {
    font-size: 3.25rem;
  }

  .subtitle {
    font-size: 1.3rem;
  }

  .hero-cat {
    position: relative;
    left: auto;
    top: auto;
    display: block;
    height: 380px;
    margin: 0 auto;
    padding-bottom: 1rem;
  }
}
</style>
