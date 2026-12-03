
<template>
  <Navbar />
  <div class="login-container">
    <h2>Login</h2>
    <form @submit.prevent="handleLogin">
      <div class="mb-3">
        <label>Username</label>
        <input type="text" v-model="username" class="form-control" required />
      </div>

      <div class="mb-3">
        <label>Password</label>
        <input type="password" v-model="password" class="form-control" required />
      </div>

      <button type="submit" class="btn btn-custom w-100" :disabled="loading">
        {{ loading ? 'Logging in...' : 'Login' }}
      </button>
      <p class="mt-3">
        Don't have an account? <router-link to="/register">Register here</router-link>
      </p>

      <p v-if="error" class="text-danger mt-2">{{ error }}</p>
      <p v-if="success" class="text-success mt-2">{{ success }}</p>
    </form>
  </div>
</template>

<script>
import Navbar from '@/components/main/Navbar.vue';
import { API_BASE_URL } from '@/config';

export default {
  name: 'Login',
  components: {
    Navbar,
  },
  data() {
    return {
      username: '',
      password: '',
      loading: false,
      error: '',
      success: '',
    };
  },
  methods: {
    async handleLogin() {
      this.loading = true;
      this.error = '';
      this.success = '';
      try {
        const response = await fetch(API_BASE_URL + '/login', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            username: this.username,
            password: this.password,
          }),
        });
        const result = await response.json();
        
        if (!response.ok || !result.success) {
          throw new Error(result.message || 'Login failed');
        }
        
        const {  token, user } = result.data;

        if (!token || !user || !user.role ) {
          throw new Error('Invalid login response');
        }
        localStorage.setItem('token', token);
        this.success = 'Login successful! Redirecting...';

        setTimeout(() => {
         if (user.role === 'admin') {
            this.$router.push('/admin/dashboard');
          } else {
            this.$router.push('/user/dashboard');
          }
        }, 1000);
      } catch (err) {
        this.error = err.message || 'An error occurred during login';
      } finally {
        this.loading = false;
      }
    },
  },
};
</script>

<style scoped>
.login-container {
  max-width: 400px;
  margin: 50px auto;
  padding: 20px;
  border: 1px solid #ccc;
  border-radius: 5px;
  background-color: #f9f9f9;
}
.login-container h2 {
  text-align: center;
  margin-bottom: 20px;
}
.login-container .form-control {
  width: 100%;
  padding: 10px;
  margin-bottom: 15px;
  border: 1px solid #ccc;
  border-radius: 5px;
}
.login-container .btn {
  padding: 10px;
  font-size: 16px;
}
.login-container .text-danger {
  color: red;
}
.login-container .text-success {
  color: green;
}
.login-container p {
  text-align: center;
}
.login-container a {
  color: #007bff;
  text-decoration: none;
}
.login-container a:hover {
  text-decoration: underline;
}
.btn-custom {
  background-color: #0c0247;
  color: #fff;
}
</style>