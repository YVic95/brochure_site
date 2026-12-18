<template>
  <div class="page">
    <main>
      <div class="hero-board-block">
        <Navbar />
        <Hero />
      </div>
      <IntroVideo />
      <div id="play-and-learn">
        <PhoneTabs />
        <PhoneTabsMobile />
      </div>
      <div class="rules-footer-wrap">
        <RulesWords />
        <Footer />
      </div>
    </main>
  </div>
</template>

<script>
import Navbar from './components/Navbar.vue'
import Hero from './components/Hero.vue'
import IntroVideo from './components/IntroVideo.vue'
import PhoneTabs from './components/PhoneTabs.vue'
import PhoneTabsMobile from './components/PhoneTabsMobile.vue'
import RulesWords from './components/RulesWords.vue'
import Footer from './components/Footer.vue'

export default {
  name: 'App',
  components: {
    Navbar,
    Hero,
    IntroVideo,
    PhoneTabs,
    PhoneTabsMobile,
    RulesWords,
    Footer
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

/* RulesWords + footer share one oversized snap area */
.rules-footer-wrap {
  height: auto;
  scroll-snap-align: start;
}

/* First screen: header + hero fill exactly one viewport height. */
.hero-board-block {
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
