<template>
  <div class="container mt-4">
    <h2 class="text-center text-primary mb-4">Book a Parking Spot</h2>

    <form @submit.prevent="bookSpot">
      <div class="mb-3">
        <label class="form-label">Lot ID</label>
        <input type="text" class="form-control" :value="lot_id" disabled />
      </div>

      <div class="mb-3">
        <label class="form-label">User ID</label>
        <input type="text" class="form-control" :value="user_id" disabled />
      </div>

      <div class="mb-3">
        <label class="form-label">Parking In Time</label>
        <input type="text" class="form-control" :value="currentTime" disabled />
      </div>

      <div class="mb-3">
        <label class="form-label">Vehicle Number</label>
        <input v-model="vehicle_number" class="form-control" required />
      </div>

      <div class="d-flex justify-content-between align-items-center mt-4">
        <button type="button" @click="cancelBooking" class="btn btn-secondary">Cancel</button>
        <button type="submit" class="btn btn-warning">Submit</button>
      </div>
    </form>
  </div>
</template>

<script>
import { jwtDecode } from 'jwt-decode'; // ✅ RIGHT;
import axios from 'axios';
import { API_BASE_URL } from '@/config';

export default {
  data() {
    return {
      lot_id: this.$route.params.id,
      user_id: '',
      vehicle_number: '',
      currentTime: new Date().toLocaleString(),
    };
  },
  mounted() {
    const token = localStorage.getItem('token');
    if (token) {
      const decoded = jwtDecode(token);
      this.user_id = decoded.sub || decoded.user_id || 'User';
    }
  },
  methods: {
    async bookSpot() {
      try {
        const token = localStorage.getItem('token');
        const response = await axios.post(
          `${API_BASE_URL}/user/book_spot/${this.lot_id}`,
          { vehicle_number: this.vehicle_number },
        {
        headers: {
          Authorization: `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
    }
        );
        alert('Spot booked successfully!');
        this.$router.push('/user/dashboard');
      } catch (error) {
        alert(error.response?.data?.message || 'Booking failed');
      }
    },
    cancelBooking() {
      this.$router.push('/user/dashboard');
    },
  },
};
</script>
