<template>
  <section class="hero">
    <svg class="wave-defs" aria-hidden="true" focusable="false">
      <defs>
        <clipPath id="hero-chalkboard-clip" clipPathUnits="objectBoundingBox">
          <path
            d="M .11 0 H 1 V 1 L .908 .97 L .828 .936 L .757 .897 L .695 .855 L .642 .81 L .596 .762 L .557 .712 L .523 .661 L .494 .608 L .468 .555 L .446 .501 L .425 .448 L .405 .395 L .386 .343 L .366 .294 L .344 .246 L .319 .201 L .291 .159 C .27 .13 .15 .01 .11 0 Z"
          />
        </clipPath>
      </defs>
    </svg>
    <div class="hero-card">
      <p class="greeting">Say ¡Hola! to</p>
      <h1 class="title">Do&ntilde;a Gata</h1>
      <p class="subtitle">
        and learn Spanish like<br class="tablet-subtitle-break" /> never before!
      </p>
    </div>
    <img class="hero-cat" src="../assets/cat.png" alt="Black cat sitting" />
    <div class="board-art" aria-hidden="true">
      <span class="chalk chalk-date">10.01.2027</span>
      <span class="chalk chalk-formula">a + el = al, a + la = a la</span>
      <span class="chalk chalk-hotel">Llegamos al hotel</span>
      <span class="chalk chalk-madrid">Voy a Madrid</span>
      <img class="sticker sticker-arrow-red" src="../assets/stickers/arrow-red.png" alt="" />
      <img class="sticker sticker-girl-bed" src="../assets/stickers/girl-bed.png" alt="" />
      <img class="sticker sticker-roses" src="../assets/stickers/roses.png" alt="" />
      <img class="sticker sticker-arrow-beige" src="../assets/stickers/arrow-beige.png" alt="" />
      <img class="sticker sticker-house" src="../assets/stickers/house.png" alt="" />
      <img class="sticker sticker-compass" src="../assets/stickers/compass.png" alt="" />
      <img class="sticker sticker-train" src="../assets/stickers/train.png" alt="" />
      <table class="chalk-table">
        <thead>
          <tr>
            <th scope="col">Preposition</th>
            <th scope="col">Combinations</th>
          </tr>
        </thead>
        <tbody>
          <tr class="row-de">
            <td>de</td>
            <td>acordarse de, olvidarse de, depender de, tratar de, dejar de, acabar de</td>
          </tr>
          <tr class="row-en">
            <td>en</td>
            <td>pensar en, confiar en, insistir en</td>
          </tr>
          <tr class="row-con">
            <td>con</td>
            <td>so&ntilde;ar con, contar con, encontrarse con</td>
          </tr>
          <tr class="row-a">
            <td>a</td>
            <td>empezar a, aprender a, ayudar a, acostumbrarse a, jugar a</td>
          </tr>
          <tr class="row-por">
            <td>por</td>
            <td>preocuparse por, interesarse por</td>
          </tr>
        </tbody>
      </table>
    </div>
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
  overflow-x: clip;
  flex: 1;
  min-height: 0;
  max-width: 100%;
  background: var(--color-white);
}

.wave-defs {
  position: absolute;
  width: 0;
  height: 0;
}

/* Purple wave border: offset layer behind chalk, same S-curve shifted
   toward the white side so ~24-48px peeks out along the diagonal. */
.hero::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: 0;
  background-color: var(--color-wave-low);
  background-image:
    /* dense matte sandpaper grain (tileable inline noise, no asset) */
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E"),
    linear-gradient(180deg, var(--color-wave-top) 20%, var(--color-wave-mid) 45%, var(--color-wave-low) 100%);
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
    -4.7% 6.6%
  );
}

/* Chalkboard wave: teal + tileable texture only. A cubic upper-left
   edge lets the border emerge beneath the header without a bulge. */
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
  clip-path: url(#hero-chalkboard-clip);
}

.hero-card{
  position: relative;
  z-index: 3;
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
  margin: 0 0 0 0rem;
  font-size: 4.5rem;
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

.tablet-subtitle-break {
  display: none;
}

.board-art {
  position: absolute;
  inset: 0;
  z-index: 1;
  overflow: hidden;
  pointer-events: none;
  clip-path: url(#hero-chalkboard-clip);
}

.chalk {
  position: absolute;
  margin: 0;
  font-family: var(--font-chalk);
  font-weight: 600;
  line-height: 1.1;
  white-space: nowrap;
  opacity: 0.9;
  text-shadow:
    0 0 1px currentColor,
    0 0 6px rgba(255, 255, 255, 0.15);
  /* Chalk grain: speckle mask for a dusty fill. */
  -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.8 0.8 0.8 0 -0.55'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");
  mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.8 0.8 0.8 0 -0.55'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");
  -webkit-mask-size: 160px 160px;
  mask-size: 160px 160px;
}

.chalk-date {
  top: 8%;
  left: 56%;
  transform: rotate(-6deg);
  color: var(--chalk-yellow);
  font-size: clamp(1.4rem, 1.2rem + 1.2vw, 2.3rem);
  font-size: clamp(1.4rem, 1.2rem + 1.2cqw, 2.3rem);
}

.chalk-formula {
  top: 19%;
  left: 39.5%;
  transform: rotate(-4deg);
  color: var(--chalk-pink);
  font-size: clamp(1.25rem, 1.05rem + 1.1vw, 2rem);
  font-size: clamp(1.25rem, 1.05rem + 1.1cqw, 2rem);
}

.chalk-hotel {
  top: 31%;
  left: 43%;
  transform: rotate(-7deg);
  color: var(--chalk-blue);
  font-size: clamp(1.5rem, 1.25rem + 1.4vw, 2.6rem);
  font-size: clamp(1.5rem, 1.25rem + 1.4cqw, 2.6rem);
}

.chalk-madrid {
  top: 44%;
  left: 64%;
  transform: rotate(-5deg);
  color: var(--chalk-yellow);
  font-size: clamp(1.5rem, 1.25rem + 1.4vw, 2.6rem);
  font-size: clamp(1.5rem, 1.25rem + 1.4cqw, 2.6rem);
}

/* Preposition table: real table element, top-right of the board. Thin
   chalk grid (1px solid currentColor), hand-drawn feel via slight
   rotate + chalk glow + 0.9 opacity. Outer frame is white; each body
   row tints text (and its cell borders via currentColor) cycling the
   chalk palette per mock. Fluid % + clamp() type, wraps inside its
   width so nothing spills past the wave clip. Hidden on mobile with
   the rest of .board-art. */
.chalk-table {
  position: absolute;
  top: 1.5%;
  left: 73.5%;
  width: 23%;
  max-width: 24%;
  border-collapse: collapse;
  transform: rotate(-1.5deg);
  color: var(--color-white);
  font-family: var(--font-chalk);
  font-weight: 600;
  font-size: clamp(0.6rem, 0.45rem + 0.55vw, 0.95rem);
  font-size: clamp(0.6rem, 0.45rem + 0.55cqw, 0.95rem);
  line-height: 1.25;
  overflow-wrap: break-word;
  opacity: 0.9;
  text-shadow:
    0 0 1px currentColor,
    0 0 6px rgba(255, 255, 255, 0.15);
  /* Chalk grain: same speckle mask as the script text. */
  -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.8 0.8 0.8 0 -0.55'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");
  mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.8 0.8 0.8 0 -0.55'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");
  -webkit-mask-size: 160px 160px;
  mask-size: 160px 160px;
}

.chalk-table th,
.chalk-table td {
  border: 1px solid currentColor;
  padding: 0.15em 0.4em;
  text-align: left;
  vertical-align: top;
}

.chalk-table thead tr {
  color: var(--color-white);
}

.chalk-table .row-de {
  color: var(--chalk-yellow);
}

.chalk-table .row-en {
  color: var(--chalk-pink);
}

.chalk-table .row-con {
  color: var(--chalk-blue);
}

.chalk-table .row-a {
  color: var(--chalk-yellow);
}

.chalk-table .row-por {
  color: var(--chalk-pink);
}

.sticker {
  position: absolute;
  height: auto;
  filter: drop-shadow(0 2px 3px rgba(0, 0, 0, 0.35));
}

.sticker-arrow-red {
  top: 60%;
  left: 76%;
  width: 5.5%;
  transform: rotate(8deg);
}

.sticker-girl-bed {
  top: 52%;
  left: 67%;
  width: 9.5%;
  transform: rotate(2deg);
}

.sticker-roses {
  top: 3%;
  left: 31.5%;
  width: 9.5%;
  transform: rotate(-6deg);
}

.sticker-arrow-beige {
  top: 56%;
  left: 82.5%;
  width: 5.5%;
  transform: rotate(10deg);
}

.sticker-house {
  top: 44%;
  left: 88%;
  width: 10%;
  max-width: 10%;
  transform: rotate(-2deg);
}

.sticker-compass {
  top: 21%;
  left: 67%;
  width: 4.5%;
  transform: rotate(-4deg);
}

.sticker-train {
  top: 71%;
  left: 72%;
  width: 20%;
  transform: rotate(-2deg);
}

.hero-cat {
  position: absolute;
  z-index: 2;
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

}

/* Tablet 769-1399: keep the cat centered as its height changes with the
   viewport, then ease it toward the desktop position by 1400px. Using one
   fluid rule avoids a position jump when the viewport changes orientation. */
@media (max-width: 1399px) and (min-width: 769px) {
  /* The capped top padding leaves less white space below the wave on
     taller viewports; height thresholds below keep copy lines on white. */
  .hero-card {
    max-width: min(30rem, calc(30.4vw - 10px));
    padding-left: 4%;
  }

  .greeting {
    font-size: clamp(1.5rem, calc(3.2vw - 2svh + 27px), 3rem);
  }

  .title {
    font-size: clamp(2.5rem, calc(3.2vw - 2svh + 43px), 4.5rem);
  }

  .subtitle {
    font-size: clamp(1rem, calc(1.6vw - 0.34svh + 10px), 1.9rem);
  }

  .hero-cat {
    left: calc(50vw - 31.6svh + 24px + clamp(0px, calc(42.7vw - 438px), 160px));
  }

  .chalk-date {
    left: calc(56% - (1400px - 100vw) * 0.098);
  }

  .chalk-formula {
    left: calc(39.5% - (1400px - 100vw) * 0.06);
  }

  /* The rotation pulls the label across the clip edge at narrow widths;
     ease a small rightward correction out as the board opens up. */
  .chalk-hotel {
    left: calc(
      43% - (1400px - 100vw) * 0.079 +
      clamp(0px, calc(113px - 10.2vw), 34px)
    );
    font-size: clamp(1.5rem, calc(0.9rem + 1.7cqw), 2.6rem);
  }

  .chalk-madrid {
    left: calc(64% - (1400px - 100vw) * 0.049);
  }

  .sticker-compass {
    left: calc(67% - (1400px - 100vw) * 0.049);
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 850px) {
  .hero-card {
    max-width: min(30rem, calc(29.5vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 900px) {
  .hero-card {
    max-width: min(30rem, calc(28.6vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 950px) {
  .hero-card {
    max-width: min(30rem, calc(27.7vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1000px) {
  .hero-card {
    max-width: min(30rem, calc(26.8vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1050px) {
  .hero-card {
    max-width: min(30rem, calc(26vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1100px) {
  .hero-card {
    max-width: min(30rem, calc(25.1vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1150px) {
  .hero-card {
    max-width: min(30rem, calc(24.4vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1200px) {
  .hero-card {
    max-width: min(30rem, calc(23.7vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1250px) {
  .hero-card {
    max-width: min(30rem, calc(23vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1300px) {
  .hero-card {
    max-width: min(30rem, calc(22.2vw - 10px));
  }
}

@media (max-width: 1399px) and (min-width: 769px) and (min-height: 1350px) {
  .hero-card {
    max-width: min(30rem, calc(21.6vw - 10px));
  }
}

@media (max-width: 1025px) and (min-width: 769px) {
  .tablet-subtitle-break {
    display: inline;
  }
}

@media (max-width: 768px) {
  .hero {
    height: auto;
    min-height: 0;
    display: flex;
    flex-direction: column;
    --band: 380px;
    --band: clamp(320px, 45svh, 460px);
    padding-top: 380px;
    padding-top: var(--band);
  }

  .hero::before {
    inset: 0 0 auto 0;
    height: 414px;
    height: calc(var(--band) + 34px);
    clip-path: none;
  }

  .hero::after {
    inset: 0 0 auto 0;
    height: 380px;
    height: var(--band);
    clip-path: none;
  }

  .hero-card {
    position: relative;
    z-index: 3;
    max-width: none;
    margin: 3.5rem 1rem 0;
    padding: 2.5rem 1.5rem;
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
    position: absolute;
    z-index: 2;
    --cat-h: min(calc(var(--band) * 0.75), 320px);
    left: -2%;
    top: 183px;
    top: calc(var(--band) + 88px - var(--cat-h));
    display: block;
    height: 285px;
    height: var(--cat-h);
    width: auto;
    max-width: 70vw;
    margin: 0;
    padding: 0;
    object-fit: contain;
  }

  .board-art {
    display: block;
    top: 0;
    left: 0;
    right: 0;
    bottom: auto;
    height: 380px;
    height: var(--band);
    overflow: hidden;
    pointer-events: none;
    clip-path: none;
  }

  .chalk-table,
  .sticker-girl-bed,
  .sticker-arrow-red,
  .sticker-arrow-beige {
    display: none;
  }

  .chalk-date {
    top: 4%;
    left: auto;
    right: 3%;
    font-size: clamp(1.35rem, 0.9rem + 4vw, 1.75rem);
  }

  .chalk-formula {
    top: 26%;
    left: 8%;
    font-size: clamp(0.95rem, 0.55rem + 3.4vw, 2.5rem);
  }

  .chalk-hotel {
    top: 37%;
    left: 12%;
    font-size: clamp(1.1rem, 0.7rem + 3.4vw, 2.5rem);
  }

  .chalk-madrid {
    top: 60%;
    left: 44%;
    transform: rotate(18deg);
    font-size: clamp(1.7rem, 1rem + 5vw, 2.3rem);
  }

  .sticker-roses {
    top: 2%;
    left: 3%;
    width: 24%;
  }

  .sticker-house {
    top: 29%;
    left: 66%;
    width: 24%;
    max-width: 24%;
    transform: rotate(-8deg);
  }

  .sticker-compass {
    top: 48%;
    left: 30%;
    width: 12%;
  }

  .sticker-train {
    top: 72%;
    left: 47%;
    width: 38%;
    transform: scaleX(-1) rotate(-19deg);
  }
}
</style>
