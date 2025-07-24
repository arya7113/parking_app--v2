<template>
  <div class="center-layout">
    <Navbar />
    <div class="content-wrapper">
      <div class="slot-container">
        <slot></slot>
      </div>
    </div>
  </div>
</template>

<script>
import Navbar from '@/components/main/Navbar.vue';

export default {
  name: 'CenterLayout',
  components: {
    Navbar,
  },
};
</script>

<style scoped>
.center-layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  background-color: #f8f9fa;
}

.content-wrapper {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
}

.slot-container {
  width: 100%; /* Increase this percentage as needed */
  max-width: 600px; /* Optional max width */
}
nav {
  width: 100%;
}
</style>