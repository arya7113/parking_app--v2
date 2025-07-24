
<template>
    <Navbar />
    <div class="container mt-5 pt-5">
        <h1>Admin Dashboard</h1>
        <p>Welcome to the admin dashboard. Here you can manage users, view reports, and perform administrative tasks.</p>
        <p>Use the navigation bar to access different sections of the admin panel.</p>
        <p>For more information, refer to the documentation or contact support.</p>
    </div>
</template>

<script >
import Navbar from '@/components/main/Navbar.vue';

export default {
  name: 'AdminDashboard',
  components: {
    Navbar,
  },
};
</script>


<style scoped>
.container {
  max-width: 800px;
  margin: auto;
  padding: 20px;
}
h1 {
  text-align: center;
  margin-bottom: 20px;
}

</style>