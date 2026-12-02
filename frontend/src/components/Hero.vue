<template>
  <section class="hero">
    <img class="hero-blob" src="../assets/hero-blob.png" alt="" aria-hidden="true" />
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
  height: 860px;
  background-color: var(--color-chalkboard);
  background-image:
    linear-gradient(
      color-mix(in srgb, var(--color-chalkboard) 82%, transparent),
      color-mix(in srgb, var(--color-chalkboard) 82%, transparent)
    ),
    url('../assets/chalkboard-texture.png');
  background-size: 512px 512px;
  background-repeat: repeat;
}

.hero-blob {
  position: absolute;
  left: 0;
  top: 0;
  height: 100%;
  width: auto;
  pointer-events: none;
}

.hero-copy {
  position: relative;
  z-index: 2;
  max-width: 30rem;
  padding: 20.5% 0 0 7.3%;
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
  background: var(--color-lime);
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
  .hero-copy {
    max-width: 26rem;
  }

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

@media (max-width: 768px) {
  .hero {
    height: auto;
    min-height: 0;
    display: flex;
    flex-direction: column;
  }

  .hero-blob {
    position: relative;
    width: 100%;
    height: auto;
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
