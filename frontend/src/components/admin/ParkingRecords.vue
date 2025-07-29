<template>
  <AdminLayout />
  <div class="container mt-4">
    <h3 class="text-center text-primary mb-5 fw-bold text-decoration-underline">All Parking Records</h3>
    <table class="table table-striped">
      <thead>
        <tr>
          <th>S.No.</th>
          <th>User</th>
          <th>Lot</th>
          <th>Spot</th>
          <th>Vehicle</th>
          <th>Check-in</th>
          <th>Check-out</th>
          <th>Amount</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(record, index) in records" :key="record.id">
          <td>{{ index + 1 }}</td>
          <td>{{ record.username }}</td>
          <td>{{ record.lot }}</td>
          <td>{{ record.spot_number }}</td>
          <td>{{ record.vehicle_number }}</td>
          <td>{{ record.check_in }}</td>
          <td>{{ record.check_out || '-' }}</td>
          <td>{{ record.amount || '0.00' }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import { API_BASE_URL } from '@/config';
import axios from 'axios';
import AdminLayout from '@/layouts/AdminLayout.vue';

export default {
  name: 'AdminParkingRecords',
  components: { 
    AdminLayout 
  },
  data() {
    return {
      records: []
    };
  },
  mounted() {
    this.fetchParkingRecords();
  },
  methods: {
    async fetchParkingRecords() {
      const token = localStorage.getItem('token');
      try {
        const response = await axios.get(`${API_BASE_URL}/admin/parking_records`, {
          headers: { Authorization: `Bearer ${token}` }
        });
        this.records = response.data.data;
      } catch (err) {
        console.error('Failed to fetch parking records:', err);
      }
    }
  }
};
</script>
