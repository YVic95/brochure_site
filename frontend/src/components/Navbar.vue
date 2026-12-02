<template>
  <header class="navbar">
    <span class="wave-bridge" aria-hidden="true"></span>
    <a href="#" class="brand">GatoLingo</a>
    <nav class="links" aria-label="Primary">
      <a href="#">ABOUT US</a>
      <a href="#">SERVICES</a>
      <a href="#">CLIENTS</a>
      <a href="#">IMPACT PROJECTS</a>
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
  z-index: 1;
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 2rem;
  padding: 1.6rem 3rem;
  overflow: visible;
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

.wave-bridge {
  --wave-bridge-mask: url("data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20viewBox=%270%200%201000%20100%27%20preserveAspectRatio=%27none%27%3E%3Cpath%20fill=%27white%27%20d=%27M0%200%20C180%200%20400%2012%20600%2035%20S880%2078%201000%20100%20C900%2090%20800%2073%20600%2056%20C400%2037%20200%2020%200%2018%20Z%27/%3E%3C/svg%3E");
  position: absolute;
  top: calc(100% - 1px);
  left: 0;
  z-index: 1;
  width: clamp(18rem, 21vw, 26rem);
  height: clamp(3rem, 3.6vw, 4.5rem);
  pointer-events: none;
  background-color: var(--color-wave-low);
  background-image:
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.55' numOctaves='3' seed='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)' opacity='0.4'/%3E%3C/svg%3E"),
    linear-gradient(180deg, var(--color-wave-top) 0%, var(--color-wave-mid) 45%, var(--color-wave-low) 100%);
  background-size: 180px 180px, 100% 100%;
  background-repeat: repeat, no-repeat;
  -webkit-mask-image: var(--wave-bridge-mask);
  -webkit-mask-size: 100% 100%;
  -webkit-mask-repeat: no-repeat;
  mask-image: var(--wave-bridge-mask);
  mask-size: 100% 100%;
  mask-repeat: no-repeat;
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

@media (max-width: 768px) {
  .navbar {
    grid-template-columns: 1fr;
    justify-items: center;
    gap: 1rem;
    padding: 1.5rem 1.25rem;
    overflow: hidden;
    z-index: auto;
  }

  .wave-bridge {
    display: none;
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
