<template>
  <div>
    <Navbar /> 
    <SideBar />
    <main class="content-area">
      <router-view />
    </main>
  </div>
</template>

<script>
import SideBar from '@/components/admin/SideBar.vue';
import Navbar from '@/components/main/Navbar.vue'; 

export default {
  name: 'AdminLayout',
  components: {
    SideBar,
    Navbar,
  },
};
</script>

<style scoped>
.content-area {
  margin-left: 50px; 
  padding: 1rem;
  margin-top: 50px; 
}
</style>
