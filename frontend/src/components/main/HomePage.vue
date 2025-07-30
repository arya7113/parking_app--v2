<template>
    <Navbar />
    <div class="text-center">
      
    <h1 class="display-4">Welcome to Easy Peasy ParkEasy</h1>
    <router-link v-if= "!isLoggedIn" to="/register" class="btn btn-custom btn-lg mx-2">Register</router-link>
    <router-link v-if= "!isLoggedIn" to="/login" class="btn btn-outline-secondary btn-lg mx-2">Login</router-link>
    </div>
    
  </template>
  
  <script>
  import Navbar from '@/components/main/Navbar.vue';
  
  export default {
    name: 'HomePage',
    components: {
      Navbar,
    },
    mounted() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    },
  };
  </script>

<style>
  .btn-custom {
    background-color: #0c0247;
    color: #fff;
  }
</style>