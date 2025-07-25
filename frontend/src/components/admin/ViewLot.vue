<template>
  <div class="container mt-5" v-if="lot">
    <div class="card shadow-sm border border-dark p-4">
      <h3 class="text-center mb-4 text-primary fw-bold">Parking Lot Details</h3>
      <div><strong>Lot ID:</strong> {{ lot.id }}</div>
      <div><strong>Location Name:</strong> {{ lot.location_name }}</div>
      <div><strong>Address:</strong> {{ lot.address }}</div>
      <div><strong>Pin Code:</strong> {{ lot.pin_code }}</div>
      <div><strong>Total Spots:</strong> {{ lot.total_spots }}</div>
      <div><strong>Available Spots:</strong> {{ lot.available_spots }}</div>
      <div><strong>Price Per Hour:</strong> ₹{{ lot.price_per_hour }}</div>
      <router-link to="/admin/dashboard" class="btn btn-secondary mt-4">Close</router-link>
    </div>
  </div>
  <div v-else class="text-center mt-5">
    <div class="spinner-border text-primary" role="status"></div>
    <p class="mt-3">Loading lot details...</p>
  </div>
</template>

<script>
import axios from 'axios';
import { API_BASE_URL } from '@/config';

export default {
  name: 'ViewLot',
  data() {
    return {
      lot: null,
    };
  },
  mounted() {
    this.fetchLot();
  },
  methods: {
    fetchLot() {
      const lotId = this.$route.params.id;
      axios.get(`${API_BASE_URL}/admin/get_lot/${lotId}`, {
        headers: {
          Authorization: 'Bearer ' + localStorage.getItem('token'),
        },
      })
      .then((res) => {
        if (res.data.success) {
          this.lot = res.data.data.lot;
        } else {
          console.error('Backend returned failure:', res.data.message);
          alert('Failed to load lot data.');
        }
      })
      .catch((err) => {
        console.error('Error fetching lot:', err);
        alert('Error fetching lot. Please check your connection or login again.');
      });
    }
  }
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