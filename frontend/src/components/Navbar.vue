<template>
  <header class="navbar">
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
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 2rem;
  padding: 1.6rem 3rem;
  background: var(--color-header-dark);
  overflow: hidden;
  isolation: isolate;
}

.navbar::before,
.navbar::after {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 0;
}

.navbar::before {
  background: var(--color-header-light);
  clip-path: polygon(0 0, 30% 0, 20% 100%, 0 100%);
}

.navbar::after {
  background: var(--color-header-mid);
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
