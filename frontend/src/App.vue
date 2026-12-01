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
  font-family: 'Nunito', 'Avenir', 'Helvetica Neue', Arial, sans-serif;
  color: #2e2e3a;
  min-height: 100vh;
  background: #ffffff;
}

main {
  display: block;
}
</style>
