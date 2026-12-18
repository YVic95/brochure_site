<template>
  <header class="navbar">
    <a href="#" class="brand">GatoLingo</a>
    <nav class="links" aria-label="Primary">
      <a href="#intro-video">VIDEO LESSONS</a>
      <a href="#play-and-learn">PLAY AND LEARN</a>
      <a href="#rules-words">PRACTICE</a>
      <a href="#">PRIVACY POLICY</a>
    </nav>
    <a href="#" class="contact">Waiting List</a>
  </header>
</template>

<script>
export default {
  name: 'Navbar'
}
</script>

<style scoped>
.navbar {
  position: relative;
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 2rem;
  padding: 1.6rem 3rem;
  overflow: hidden;
  isolation: isolate;
}

.navbar,
.navbar::before,
.navbar::after {
  background-color: var(--color-wave-low);
  background-image:
    /* dense matte sandpaper grain (tileable inline noise, no asset) */
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E"),
    linear-gradient(90deg, var(--color-wave-top) 0%, var(--color-wave-mid) 45%, var(--color-wave-low) 100%);
  background-size: 180px 180px, 100% 100%;
  background-repeat: repeat, no-repeat;
}

.navbar::before,
.navbar::after {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 0;
}

.navbar::before {
  clip-path: polygon(0 0, 30% 0, 20% 100%, 0 100%);
}

.navbar::after {
  clip-path: polygon(30% 0, 72% 0, 58% 100%, 20% 100%);
}

.brand,
.links,
.contact {
  position: relative;
  z-index: 1;
}

.brand {
  justify-self: start;
  font-weight: 700;
  font-size: 1.25rem;
  letter-spacing: 0.14em;
  color: var(--color-white);
  text-decoration: none;
  white-space: nowrap;
}

.links {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 2.5rem;
}

.links a {
  font-size: 0.85rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  color: var(--color-white);
  text-decoration: none;
  white-space: nowrap;
}

.links a:hover {
  opacity: 0.75;
}

.contact {
  justify-self: end;
  display: inline-block;
  padding: 0.8rem 2rem;
  border-radius: 999px;
  background: var(--color-white);
  border: 2px solid var(--color-white);
  color: var(--color-ink);
  font-size: 0.85rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-decoration: none;
  white-space: nowrap;
}

.contact:hover {
  background: transparent;
  color: var(--color-white);
}

@media (min-width: 769px) and (max-width: 1400px) {
  .navbar {
    grid-template-columns: max-content minmax(0, 1fr) max-content;
    gap: 0.35rem clamp(0.5rem, 1.2vw, 1rem);
    padding: 1.2rem clamp(1rem, 3vw, 3rem);
  }

  .brand {
    grid-column: 1;
    grid-row: 1;
  }

  .contact {
    grid-column: 3;
    grid-row: 1;
    padding: 0.55rem 1rem;
  }

  .links {
    grid-column: 2;
    grid-row: 1;
    flex-wrap: nowrap;
    gap: clamp(0.5rem, 1vw, 0.9rem);
  }
}

@media (max-width: 768px) {
  .navbar {
    grid-template-columns: 1fr;
    justify-items: center;
    gap: 1rem;
    padding: 1.5rem 1.25rem;
  }

  .brand,
  .contact {
    justify-self: center;
  }

  .links {
    flex-direction: column;
    gap: 0.75rem;
  }
}
</style>
