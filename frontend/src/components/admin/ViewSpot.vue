<template>
    <div class="container mt-5" v-if ="spot">
        <div class="card shadow-sm border border-dark h-100">
            <h3 class="text-center mb-5 fw-bold text-decoration-underline">Spot Details</h3>
            <div class="mb-3"><strong>Spot ID:</strong> {{ spot.id }}</div>
            <div class="mb-3"><strong>Status:</strong> {{ spot.status }}</div>

            <div v-if="spot.status === 'available'">
                <button class="btn btn-danger" @click="deleteSpot">Delete Spot</button>
                <router-link to="/admin/dashboard" class="btn btn-secondary ml-2">Close</router-link>
            </div>

            <div v-else>
                <hr>
                <h5 class="text-info mb-3">Occupied Parking Spot Details</h5>
                <div><strong>Customer ID:</strong> {{ spot.reservation.user_id }}</div>
                <div><strong>Vehicle Number:</strong> {{ spot.reservation.vehicle_number }}</div>
                <div><strong>Date/Time of Parking:</strong> {{ spot.reservation.parking_in_time }}</div>
                <div><strong>Estimated Exit Time:</strong> {{ spot.reservation.parking_out_time }}</div>
                <div><strong>Estimated Parking Cost:</strong> ₹{{ spot.reservation.total_amount }}</div>
                <router-link to="/admin/dashboard" class="btn btn-secondary mt-3">Close</router-link>
            </div>
        </div>
    </div>
</template>

<script>
import axios from 'axios';
import { API_BASE_URL } from '@/config';

export default {
    name: 'ViewSpot',
    data() {
        return {
            spot: null,
        };
    },
    mounted() {
        this.fetchSpot();
    },
    methods: {
        fetchSpot() {
            const spotId = this.$route.params.id;
            axios.get(`${API_BASE_URL}/admin/view_spot/${spotId}`, {
                headers: {
                    Authorization: 'Bearer ' + localStorage.getItem('token')
                },
            }).then((res) => {
                if (res.data.success) {
                    this.spot = res.data.data;
                }else {
                    console.error('Backend returned failure:', res.data.message);
                    }
                })
                .catch((err) => {
                    console.error('Failed to fetch spot:', err);
                    alert('Error fetching spot. Please check your connection or login again.');
                }); 
        },
        deleteSpot() {
            const spotId = this.$route.params.id;
            if (confirm('Are you sure you want to delete this spot?')) {
                axios.delete(`${API_BASE_URL}/admin/delete_spot/${spotId}`, {
                    headers: {
                        Authorization: 'Bearer ' + localStorage.getItem('token')
                    },
                }).then((res) => {
                    if (res.data.success) {
                        this.$router.push('/admin/dashboard');
                        alert('Spot deleted successfully');
                    } else {
                        console.error('Backend returned failure:', res.data.message);
                    }
                }).catch((err) => {
                    console.error('Failed to delete spot:', err);
                    alert('Error deleting spot. Please try again.');
                });
            }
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