<template>
  <div class="page">
    <Navbar />
    <main>
      <Hero />
    </main>
  </div>
</template>

<script>
import Navbar from './components/Navbar.vue'
import Hero from './components/Hero.vue'

export default {
  name: 'App',
  components: {
    Navbar,
    Hero
  }
}
</script>

<style scoped>
.page {
  font-family: var(--font-sans);
  color: var(--color-ink);
  min-height: 100vh;
  background: var(--color-white);
}

main {
  display: block;
}
</style>
