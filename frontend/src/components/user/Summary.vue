<template>
    <UserLayout />
    <div class="container mt-4">
      <h3 class="text-center text-primary mb-4">{{ username.toUpperCase() }}'s Summary</h3>
      <div class="row">
        <div class="col-md-6">
            <h5>Spending per Parking Lot</h5>
            <div v-if="pie_chart">
            <img :src="`data:image/png;base64,${pie_chart}`" class="img-fluid" alt="Spending Chart" />
            </div>
            <p v-else class="text-muted">No spending data available.</p>
        </div>

        <div class="col-md-6">
            <h5>Parking Lot Usage</h5>
            <div v-if="bar_chart">
            <img :src="`data:image/png;base64,${bar_chart}`" class="img-fluid" alt="Usage Chart" />
            </div>
            <p v-else class="text-muted">No parking usage data available.</p>
        </div>
        </div>
    </div>
        
</template>

<script>
import UserLayout from '@/layouts/UserLayout.vue';
import axios from 'axios';
import { API_BASE_URL } from '@/config';

export default {
  name: 'Summary',
  components: {
    UserLayout,
  },
  data() {
    return {
      username: '',
      pie_chart: null,
      bar_chart: null,
    };
  },
  mounted() {
    this.fetchSummaryData();
  },
  methods: {
    async fetchSummaryData() {
        try{
            const token = localStorage.getItem('token');
      const response = await axios.get(`${API_BASE_URL}/user/summary`, {
          headers: {
              Authorization: `Bearer ${token}`
          }
      });

      if (response.data.success) {
          const data = response.data.data;
          this.username = data.username || User;
          this.pie_chart = data.pie_chart;
          this.bar_chart = data.bar_chart;
      } else {
          alert(response.data.message || 'Failed to fetch summary');
      }
        } catch (error) {
            console.error('Error fetching summary:', error);
            alert('Error loading summary');
        }
    },
  },
};
</script>
