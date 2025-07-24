<template>
  <nav class="navbar navbar-dark bg-dark px-3">
    <router-link class="navbar-brand" to="/">ParkEasy</router-link>

    <ul class="navbar-nav d-flex flex-row">
      <li class="nav-item" v-if="!isLoggedIn">
        <router-link to="/login" class="nav-link px-2">Login</router-link>
      </li>
      <li class="nav-item" v-if="!isLoggedIn">
        <router-link to="/register" class="nav-link px-2">Register</router-link>
      </li>
      <li class="nav-item" v-if="isLoggedIn && role === 'admin'">
        <router-link to="/admin/dashboard" class="nav-link px-2">Admin Dashboard</router-link>
      </li>
      <li class="nav-item" v-if="isLoggedIn && role === 'user'">
        <router-link to="/user/dashboard" class="nav-link px-2">User Dashboard</router-link>
      </li>
      <li class="nav-item" v-if="isLoggedIn">
        <button @click="logout" class="btn btn-sm btn-outline-light ms-2">Logout</button>
      </li>
    </ul>
  </nav>
</template>


<script>
export default {
  name: 'Navbar',
  computed: {
    isLoggedIn() {
      return !!localStorage.getItem('token');
    },
    role() {
      return localStorage.getItem('role');
    }
  },
  methods: {
    logout() {
      localStorage.removeItem('token');
      localStorage.removeItem('role');
      this.$router.push('/login');
    }
  }
};
</script>

<style scoped>
.navbar {
  width: 100%;
  position: fixed;
  top: 0;
  left: 0;
  z-index: 1000;
}
.navbar-brand {
  font-size: 1.5rem;
  font-weight: bold;      
}
.nav-link {
  color: #fff;
}
.nav-link:hover {
  color: #ddd;
}
.btn {
  color: #fff;
}
.btn:hover {
  color: #ddd;
}       
</style>