<template>
  <div class="container mt-4">
    <h3 class="text-center text-primary mb-5 fw-bold text-decoration-underline">Create New Parking Lot</h3>
    <form @submit.prevent="createLot">
      <div class="mb-3">
        <label class="form-label">Location Name</label>
        <input v-model="lot.location_name" class="form-control" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Address</label>
        <input v-model="lot.address" class="form-control" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Pin Code</label>
        <input v-model="lot.pin_code" class="form-control" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Total Spots</label>
        <input v-model="lot.total_spots" class="form-control" type="number" required />
      </div>

      <div class="mb-3">
        <label class="form-label">Price Per Hour</label>
        <input v-model="lot.price_per_hour" class="form-control" type="number" step="0.1" required />
      </div>
      <div class="d-flex justify-content-between align-items-center mb-2">
        <button type="button" @click="cancelEdit" class="btn btn-secondary">Cancel</button>
        <button type="submit" class="btn btn-success">Create Lot</button>
      </div>
    </form>

    <div v-if="error" class="alert alert-danger mt-3">{{ error }}</div>
    <div v-if="success" class="alert alert-success mt-3">{{ success }}</div>
  </div>
</template>

<script>
import axios from 'axios';
import { API_BASE_URL } from '@/config';

export default {
  name: 'CreateLot',
  data() {
    return {
      lot: {
        location_name: '',
        address: '',
        pin_code: '',
        total_spots: '',
        price_per_hour: '',
      },
      error: '',
      success: '',
    };
  },
  methods: {
    async createLot(){
        this.error = '';
        this.success = '';
        try {
            const token = localStorage.getItem('token');
            const response = await axios.post(`${API_BASE_URL}/admin/create_lot`, this.lot, {
                headers: {
                    Authorization: `Bearer ${token}`,
                    'Content-Type': 'application/json',
                },
            });
            if (response.data.success) {
              this.$router.push('/admin/dashboard');  // immediate redirect on success
            } else {
              this.error = 'Failed to create parking lot: ' + response.data.message;

              // Redirect to login if it's an auth-related issue
              if (response.data.message.toLowerCase().includes('unauthorized')) {
                this.$router.push('/login');
              }
            }
          } catch (error) {
              console.error('Error creating lot:', error);
              this.error = 'An error occurred while creating the parking lot. Please try again.';
          }
    },
    cancelEdit() {
      this.$router.push('/admin/dashboard');
    },
  },    
};
</script>   

<style scoped>
.container {
  max-width: 500px;
  margin: 100px auto;
  padding: 30px;
  border: 1px solid #ddd;
  border-radius: 10px;
  background-color: #fff;
}
</style>