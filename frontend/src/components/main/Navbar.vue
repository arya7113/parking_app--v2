<template>
  <nav class="navbar navbar-dark bg-dark px-3">
    <div class="container-fluid d-flex justify-content-between align-items-center">
      <!-- Left: Logo -->
      <router-link class="navbar-brand fw-bold" to="/">My Park Place</router-link>

      <!-- Right: Nav Links -->
      <div class="d-flex align-items-center gap-3">
        <router-link v-if="!isLoggedIn" class="nav-link text-light" to="/login">Login</router-link>
        <router-link v-if="!isLoggedIn" class="nav-link text-light" to="/register">Register</router-link>

        <router-link v-if="isLoggedIn && userRole === 'user'" class="nav-link text-light" to="/user/dashboard">Dashboard</router-link>

        <template v-if="isLoggedIn && userRole === 'admin'">
          <router-link class="nav-link text-light" to="/admin">Dashboard</router-link>
          <router-link class="nav-link text-light" to="/admin/users">Users</router-link>
          <router-link class="nav-link text-light" to="/admin/summary">Summary</router-link>
        </template>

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
    }
  },
  computed: {
    isLoggedIn() {
      return !!localStorage.getItem("access_token");
    }
  },
  mounted() {
    const user = JSON.parse(localStorage.getItem("user"));
    this.userRole = user?.role || null;
  },
  methods: {
    logout() {
      localStorage.removeItem("access_token");
      localStorage.removeItem("user");
      this.$router.push("/login");
    }
  }
}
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
