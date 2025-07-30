<template>
  <nav class="navbar navbar-dark custom-bg px-3">
    <div class="container-fluid d-flex justify-content-between align-items-center">
      <!-- Left: Logo -->
      <router-link class="navbar-brand fw-bold" to="/">ParkEasy</router-link>

      <!-- Right: Nav Links -->
      <div class="d-flex align-items-center gap-3">
        <router-link v-if="!isLoggedIn && $route.path !== '/login' && $route.path !== '/'" class="nav-link text-light" to="/login">Login</router-link>
        
        <router-link v-if="!isLoggedIn && $route.path !== '/register' && $route.path !== '/'" class="nav-link text-light" to="/register">Register</router-link>

        <button v-if="isLoggedIn" class="btn btn-outline-light btn-sm" @click="logout">Logout</button>
      </div>
    </div>
  </nav>
</template>

<script>
export default {
  data() {
    return {
      userRole: null
    };
  },
  computed: {
    isLoggedIn() {
      return !!localStorage.getItem("token");
    }
  },
  mounted() {
    const user = JSON.parse(localStorage.getItem("user"));
    this.userRole = user?.role || null;
  },
  methods: {
    logout() {
      localStorage.removeItem("token");
      localStorage.removeItem("user");
      this.$router.push("/login");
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
.custom-bg {
  background-color: #0c0247; /* or any hex/rgb/rgba color */
}

</style>
