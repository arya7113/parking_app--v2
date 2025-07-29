<template>
  <nav class="d-md-block custom-bg sidebar text-white">
    <div class="position-sticky pt-3">
      <ul class="nav flex-column">
        <li class="nav-item">
          <router-link class="nav-link text-white" to="/admin/dashboard">Dashboard</router-link>
        </li>
        <li class="nav-item">
          <router-link class="nav-link text-white" to="/admin/user_view">Users</router-link>
        </li>
        <li class="nav-item">
          <router-link class="nav-link text-white" to="/admin/parking_record">Parking Record</router-link>
        </li>
        <li class="nav-item">
          <router-link class="nav-link text-white" to="/admin/summary">Summary</router-link>
        </li>
      </ul>
    </div>
  </nav>
</template>

<script>
export default {
  name: 'SideBar',
};
</script>

<style scoped>
.sidebar {
  width: 200px;
  height: calc(100vh - 56px); /* Adjust for navbar height */
  position: fixed;
  top: 56px;
  bottom: 0;
  left: 0;
  z-index: 100;
  padding-top: 1rem;

}
.nav-link:hover {
  background-color: #173555;
}
.custom-bg {
  background-color: #0c0247; 
}
</style>
