<template>
    <AdminLayout />
        <div class="container mt-5">
            <h2 class="text-center text-primary mb-5 fw-bold text-decoration-underline" style="font-size: 2rem;">Parking Lots</h2>

            <div class="row g-4">
                <div v-for="lot in lots" :key="lot.id" class="col-md-4">
                    <div class="card shadow-sm border border-dark h-100">
                        <div class="card-body">
                            <div class="btn btn-light w-100 mb-3 border fw-bold text-decoration-underline" style="font-size: 1.2rem;background-color: #e7f1ff; color: #003366;" @click="viewLot(lot)">{{ lot.location_name }}</div>

                            <div class="d-flex justify-content-between align-items-center mb-2">
                                <button @click="editLot(lot)" class="btn btn-outline-primary btn-sm">Edit</button>
                                <button @click="deleteLot(lot.id)" class="btn btn-outline-danger btn-sm">Delete</button>
                            </div>
                                <p class="text-success fw-semibold">Occupied: {{ lot.occupied_spots }}/{{ lot.total_spots }}</p>

                            <div class="d-flex flex-wrap">
                                <button
                                    v-for="spot in lot.spots"
                                    :key="spot.id"
                                    @click="viewSpot(spot.id)"
                                    class="btn fw-bold m-1"
                                    :class = "{
                                        'border-success text-success': spot.status === 'available',
                                        'border-danger text-danger': spot.status === 'occupied',
                                    }" style="width: 40px; height: 40px; border: 2px solid;">{{ spot.status[0].toUpperCase() }}</button>
                            </div>
                        </div>    
                    </div>
                </div>
            </div>
            <div class="text-center mt-4">
                <button @click="addLot" class="btn btn-success">+ Add Lot</button>
            </div>      
        </div>
</template>

<script>
import axios from 'axios';
import { API_BASE_URL } from '@/config';
import AdminLayout from '@/layouts/AdminLayout.vue';

export default {
    name: 'AdminDashboard',
    components: {
        AdminLayout,
    },
    data() {
        return {
            lots: [],
        };
    },
    methods: {
        fetchLots() {
            axios.get(`${API_BASE_URL}/admin/lots`, {
                headers: {
                    Authorization: 'Bearer ' + localStorage.getItem('token')
                },
            }).then((res) => {
                if (res.data.success) {
                    this.lots = res.data.data;
                }else {
                    console.error('Backend returned failure:', res.data.message);
                    }
                })
                .catch((err) => {
                    console.error('Failed to fetch lots:', err);
                    alert('Error fetching lots. Please check your connection or login again.');
                }); 
            
            },
        viewSpot(spotId) {
            this.$router.push(`/admin/view_spot/${spotId}`);
        },
        editLot(lot) {
            this.$router.push(`/admin/edit_lot/${lot.id}`);
        },
        viewLot(lot) {
            this.$router.push(`/admin/view_lot/${lot.id}`);
        },
        deleteLot(lotId) {
            if (confirm('Are you sure you want to delete this lot?')) {
                axios.delete(`${API_BASE_URL}/admin/delete_lot/${lotId}`, {
                    headers: {
                        Authorization: 'Bearer ' + localStorage.getItem('token')
                    },
                }).then((res) => {
                    if (res.data.success) {
                        this.fetchLots();
                        alert('Lot deleted successfully');
                    } else {
                        console.error('Backend returned failure:', res.data.message);
                    }
                }).catch((err) => {
                    console.error('Failed to delete lot:', err);
                    alert('Error deleting lot. Please try again.');
                });
            }
        },
        addLot() {
            this.$router.push(`/admin/create_lot`);
            },
    },
    mounted() {
        this.fetchLots();
    },
};
</script>