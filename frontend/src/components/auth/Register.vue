<template>
  <Navbar />
    <div class="fullscreen-wrapper">
      <div class="register-container">
        <h2>Register</h2>
        <form @submit.prevent="handleRegister">
          <div v-for= "(lable,key) in fieldLabels" :key="key" class="mb-3">
              <label :for="key">{{ lable }}</label>
              <input
                v-model="formData[key]"
                :type="key === 'password' ? 'password' : 'text'"
                class="form-control"
                :required="key !== 'confirmPassword'"
                :id="key"
              />
          </div>
          <button type="submit" class="btn btn-custom w-100" :disabled="loading">
            {{ loading ? 'Registering...' : 'Register' }}
          </button>
          </form>
          <p class="mt-3">
            Already have an account? <router-link to="/login">Login here</router-link>
          </p>
          <p v-if="error" class="text-danger mt-2">{{ error }}</p>
          <p v-if="success" class="text-success mt-2">{{ success }}</p>
      </div>
    </div>
</template>

<script>
import Navbar from '@/components/main/Navbar.vue';
import { API_BASE_URL } from '@/config';

export default {
  name: 'Register',
  components: {
    Navbar,
  },
  data() {
    return {
      formData: {
        username: '',
        email: '',
        password: '',
        name: '',
        phone_number: '',
        adress: '',
        pin_code: '',
      },
      loading: false,
      error: '',
      success: '',
      fieldLabels: {
        username: 'Username',
        email: 'Email',
        password: 'Password',
        name: 'Full Name',
        phone_number: 'Phone Number',
        address: 'Address',
        pin_code: 'Pin Code',
      },
    };
  },
  
  methods: {
    async handleRegister() {
      this.loading = true;
      this.error = '';
      this.success = '';
      try {
        const response = await fetch(API_BASE_URL + '/register', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(this.formData),
        });
        const result = await response.json();
        
        if (!response.ok || !result.success) {
          throw new Error(result.message || 'Registration failed');
        }

        this.success = 'Registration successful! Redirecting...';
      setTimeout(() => {
        this.$router.push('/login');
      }, 1000);
      } catch (error) {
        this.error = error.message;
      } finally {
        this.loading = false;
      } 
    },
    resetfrom() {
      this.formData = {
        username: '',
        email: '',
        password: '',
        name: '',
        phone_number: '',
        adress: '',
        pin_code: '',
      };
      this.error = '';
      this.success = '';
    },
  },
};
</script>

<style scoped>
.register-container {
  max-width: 500px;
  margin: 100px auto;
  padding: 30px;
  border: 1px solid #ddd;
  border-radius: 10px;
  background-color: #fff;
}
.btn-custom {
  background-color: #0c0247;
  color: #fff;
}
</style>