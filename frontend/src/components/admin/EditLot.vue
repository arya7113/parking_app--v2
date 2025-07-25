<template>
    <div class="container mt-5">
        <h3 class="text-center text-primary mb-5 fw-bold text-decoration-underline">Edit Parking Lot</h3>
        <form @submit.prevent="editLot">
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
                <button type="submit" class="btn btn-success">Edit Lot</button>
            </div>


        </form>
    </div>
</template>

<script>
import axios from 'axios';
import { API_BASE_URL } from '@/config';

export default {
    name: 'EditLot',
    data() {
        return {
            lot: {
                location_name: '',
                address: '',
                pin_code: '',
                total_spots: 0,
                price_per_hour: 0,
                is_active: true,
            },
        };
    },
    mounted() {
        this.fetchLot();
    },
    methods: {
        async fetchLot() {
            const lotId = this.$route.params.id;
            try {
                const token = localStorage.getItem('token');
                const response = await axios.get(`${API_BASE_URL}/admin/get_lot/${lotId}`, {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                });
                if (response.data.success) {
                    this.lot = response.data.data.lot;
                } else {
                alert('Failed to load lot details.');
                }
            } catch (error) {
                console.error('Error fetching lot:', error);
            }
        },
        async editLot() {
            const lotId = this.$route.params.id;
            this.lot.is_active = true;  // ensure it's always true

            try {
                const token = localStorage.getItem('token');
                const response = await axios.put(`${API_BASE_URL}/admin/edit_lot/${lotId}`, this.lot, {
                    headers: {
                        Authorization: `Bearer ${token}`,
                        'Content-Type': 'application/json',
                    },
                });
                if (response.data.success) {
                    this.$router.push('/admin/dashboard');
                } else {
                    alert('Failed to edit lot.');
                }
            } catch (error) {
                console.error('Error editing lot:', error);
                alert('An error occurred while editing the lot. Please try again.');
            }
        },
        cancelEdit(){
            this.$router.push('/admin/dashboard');
        }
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