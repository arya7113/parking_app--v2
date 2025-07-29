<template>
<AdminLayout />
  <div class="container mt-4">
    <h2 class="text-center text-primary mb-5 fw-bold text-decoration-underline">Admin Summary</h2>
    <div class="row">
      <div class="col-md-6">
        <div v-if="bar_chart">
          <h5>Spot Availability</h5>
          <img :src="`data:image/png;base64,${bar_chart}`" class="img-fluid" />
        </div>
      </div>
      <div class="col-md-6">
        <div v-if="pie_chart">
          <h5>Revenue Distribution</h5>
          <img :src="`data:image/png;base64,${pie_chart}`" class="img-fluid" />
        </div>
      </div>
    </div>
    <p class="mt-3"><strong>Total Available:</strong> {{ available }} | <strong>Occupied:</strong> {{ occupied }}</p>
  </div>
</template>

<script>
import AdminLayout from '@/layouts/AdminLayout.vue';
import axios from 'axios';
import { API_BASE_URL } from '@/config';

export default {
    name: 'Summary',
    components: {
        AdminLayout
    },
    data() {
    return {
      available: 0,
      occupied: 0,
      bar_chart: null,
      pie_chart: null
        };
    },
    mounted() {
        this.fetchSummary();
    },
    methods:{
        async fetchSummary(){
            try{
                const token = localStorage.getItem('token')
                const response = await axios.get(`${API_BASE_URL}/admin/summary`, {
                    headers: {
                        Authorization: `Bearer ${token}`
                    }
                });
                if (response.data.success) {
                    const data = response.data.data;
                    this.available = data.available;
                    this.occupied = data.occupied;
                    this.bar_chart = data.bar_chart;
                    this.pie_chart = data.pie_chart;
                } else {
                    alert(response.data.message || 'Failed to fetch summary');
                }
            } catch (error) {
                console.error('Error fetching summary:', error);
                alert('Error loading summary');
            }
        }
    }
}
</script>