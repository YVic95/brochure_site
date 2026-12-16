<template>
  <div class="page">
    <main>
      <div class="first-screen">
        <Navbar />
        <Hero />
      </div>
      <PhoneTabs />
      <PhoneTabsMobile />
      <RulesWords />
    </main>
  </div>
</template>

<script>
import Navbar from './components/Navbar.vue'
import Hero from './components/Hero.vue'
import PhoneTabs from './components/PhoneTabs.vue'
import PhoneTabsMobile from './components/PhoneTabsMobile.vue'
import RulesWords from './components/RulesWords.vue'

export default {
  name: 'App',
  components: {
    Navbar,
    Hero,
    PhoneTabs,
    PhoneTabsMobile,
    RulesWords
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

/* First screen: header + hero fill exactly one viewport height. */
.first-screen {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  min-height: 100svh;
  box-sizing: border-box;
  scroll-snap-align: start;
}
</style>

<style>
html {
  scroll-snap-type: y mandatory;
}
</style>
