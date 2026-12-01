<template>
  <header class="navbar">
    <a href="#" class="brand">LinguaGatto</a>
    <nav class="links" aria-label="Primary">
      <a href="#">ABOUT US</a>
      <a href="#">SERVICES</a>
      <a href="#">CLIENTS</a>
      <a href="#">IMPACT PROJECTS</a>
      <a href="#">CONTACT US</a>
    </nav>
  </header>
</template>

<script>
export default {
  name: 'Navbar'
}
</script>

<style scoped>
.navbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1.25rem 2.5rem;
  background: #ffffff;
}

.brand {
  font-weight: 800;
  letter-spacing: 0.12em;
  color: #2e2e3a;
  text-decoration: none;
}

.links {
  display: flex;
  gap: 1.75rem;
}

.links a {
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #2e2e3a;
  text-decoration: none;
}

.links a:hover {
  color: #a78bba;
}
</style>
