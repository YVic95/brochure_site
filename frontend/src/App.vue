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
  min-height: 100svh;
  display: flex;
  flex-direction: column;
  background: var(--color-white);
}

main {
  display: flex;
  flex-direction: column;
  flex: 1;
  min-height: 0;
}
</style>
