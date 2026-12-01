<template>
  <section class="hero">
    <div class="hero-copy">
      <p class="eyebrow">Welcome</p>
      <h1 class="title">Doña Gata</h1>
      <p class="subtitle">
        Placeholder hero copy — full mock copy lands with the brochure slice.
      </p>
      <div class="ctas">
        <a href="#" class="cta cta-primary">Get Started</a>
        <a href="#" class="cta cta-secondary">Learn More</a>
      </div>
    </div>
    <div class="hero-art" aria-hidden="true">
      <div class="blob"></div>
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
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 2rem;
  padding: 3rem 2.5rem 4rem;
}

.hero-copy {
  max-width: 32rem;
}

.eyebrow {
  font-weight: 700;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--color-lavender);
  margin: 0 0 0.5rem;
}

.title {
  font-size: 3rem;
  line-height: 1.05;
  color: var(--color-ink);
  margin: 0 0 1rem;
}

.subtitle {
  color: var(--color-ink);
  opacity: 0.75;
  margin: 0 0 1.5rem;
}

.ctas {
  display: flex;
  gap: 1rem;
}

.cta {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  border-radius: 999px;
  font-weight: 800;
  text-decoration: none;
}

.cta-primary {
  background: var(--color-lime);
  color: var(--color-white);
}

.cta-secondary {
  border: 2px solid var(--color-lavender);
  color: var(--color-ink);
}

.hero-art {
  flex: 1;
  display: flex;
  justify-content: center;
}

.blob {
  width: 22rem;
  height: 22rem;
  border-radius: 46% 54% 52% 48% / 48% 46% 54% 52%;
  background: var(--color-lavender);
}
</style>
