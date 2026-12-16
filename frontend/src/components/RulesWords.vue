<template>
  <section class="rules-words" aria-label="Rules and Words">
    <div class="wrap">
      <div class="heads">
        <h2>Practice the rules until you know them by heart, with no extra effort.</h2>
        <h2>Choose the words you want to learn and skip the rest, so no minute goes to waste!</h2>
      </div>
      <div class="hang" aria-hidden="true"></div>
      <div class="frame">
        <i class="bar t" aria-hidden="true"></i><i class="bar b" aria-hidden="true"></i><i class="bar l" aria-hidden="true"></i><i class="bar r" aria-hidden="true"></i>
        <div class="board">
          <img :src="lessonsSrc" alt="GatoLingo Lessons screen" />
          <img :src="wordsSrc" alt="GatoLingo Words screen" />
        </div>
      </div>
    </div>
  </section>
</template>

<script>
import lessonsSrc from '../assets/rules-words-lessons.webp'
import wordsSrc from '../assets/rules-words-words.webp'

export default {
  name: 'RulesWords',
  data() {
    return {
      lessonsSrc,
      wordsSrc
    }
  }
}
</script>

<style scoped>
.rules-words {
  background: var(--color-wave-mid);
  font-family: var(--font-sans);
  scroll-snap-align: start;
}

.wrap {
  max-width: 980px;
  margin: 0 auto;
  padding: 72px 32px 80px;
  box-sizing: border-box;
}

.heads {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 40px;
  margin-bottom: 36px;
  color: #15142a;
}

.heads h2 {
  margin: 0;
  font-size: clamp(1.6rem, 2.6vw, 2.4rem);
  line-height: 1.18;
  font-weight: 800;
  text-wrap: balance;
}

.hang {
  position: relative;
  height: 60px;
  width: 60%;
  margin: 0 auto;
}

.hang::before,
.hang::after {
  content: "";
  position: absolute;
  bottom: -2px;
  width: 3px;
  height: 62px;
  background: linear-gradient(#cdb68f, #8c7048);
  transform-origin: bottom;
  border-radius: 2px;
}

.hang::before {
  left: 14%;
  transform: rotate(-15deg);
}

.hang::after {
  right: 14%;
  transform: rotate(15deg);
}

.frame {
  --w: 30px;
  position: relative;
  padding: var(--w);
  filter: drop-shadow(0 28px 30px rgba(30, 18, 8, 0.45));
}

.bar {
  position: absolute;
  background-color: #a9794a;
}

.bar.t,
.bar.b {
  left: 0;
  right: 0;
  height: var(--w);
  background-image: url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20width%3D%22600%22%20height%3D%22600%22%3E%3Cfilter%20id%3D%22f%22%20x%3D%220%22%20y%3D%220%22%20width%3D%22100%25%22%20height%3D%22100%25%22%3E%3CfeTurbulence%20type%3D%22fractalNoise%22%20baseFrequency%3D%220.008%200.22%22%20numOctaves%3D%224%22%20seed%3D%224%22/%3E%3CfeColorMatrix%20values%3D%220%200%200%200%20.20%20%200%200%200%200%20.10%20%200%200%200%200%20.04%20%202.2%200%200%200%20-.75%22/%3E%3C/filter%3E%3Crect%20width%3D%22600%22%20height%3D%22600%22%20filter%3D%22url%28%23f%29%22/%3E%3C/svg%3E"), linear-gradient(#c79562, #a9794a 40%, #8d6137);
}

.bar.l,
.bar.r {
  top: 0;
  bottom: 0;
  width: var(--w);
  background-image: url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20width%3D%22600%22%20height%3D%22600%22%3E%3Cfilter%20id%3D%22f%22%20x%3D%220%22%20y%3D%220%22%20width%3D%22100%25%22%20height%3D%22100%25%22%3E%3CfeTurbulence%20type%3D%22fractalNoise%22%20baseFrequency%3D%220.22%200.008%22%20numOctaves%3D%224%22%20seed%3D%229%22/%3E%3CfeColorMatrix%20values%3D%220%200%200%200%20.20%20%200%200%200%200%20.10%20%200%200%200%200%20.04%20%202.2%200%200%200%20-.75%22/%3E%3C/filter%3E%3Crect%20width%3D%22600%22%20height%3D%22600%22%20filter%3D%22url%28%23f%29%22/%3E%3C/svg%3E"), linear-gradient(90deg, #c79562, #a9794a 40%, #8d6137);
}

.bar.t {
  top: 0;
  clip-path: polygon(0 0, 100% 0, calc(100% - var(--w)) 100%, var(--w) 100%);
}

.bar.b {
  bottom: 0;
  clip-path: polygon(var(--w) 0, calc(100% - var(--w)) 0, 100% 100%, 0 100%);
  filter: brightness(0.78);
}

.bar.l {
  left: 0;
  clip-path: polygon(0 0, 100% var(--w), 100% calc(100% - var(--w)), 0 100%);
  filter: brightness(1.06);
}

.bar.r {
  right: 0;
  clip-path: polygon(0 var(--w), 100% 0, 100% 100%, 0 calc(100% - var(--w)));
  filter: brightness(0.88);
}

.board {
  position: relative;
  z-index: 1;
  display: flex;
  background: #2b2e30;
  box-shadow: inset 0 0 22px 4px #000b, 0 0 0 2px #0005;
}

.board img {
  display: block;
  width: 50%;
  height: auto;
}

.board img + img {
  border-left: 2px solid #0007;
}

@media (max-width: 820px) {
  .wrap {
    padding: 40px 18px 56px;
  }

  .heads {
    grid-template-columns: 1fr;
    gap: 24px;
  }

  .frame {
    --w: 18px;
  }

  .board {
    flex-direction: column;
  }

  .board img {
    width: 100%;
  }

  .board img + img {
    border-left: 0;
    border-top: 2px solid #0007;
  }
}
</style>
