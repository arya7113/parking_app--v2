<template>
    <AdminLayout />
    <div class="container mt-4">
        <h3 class="text-center text-primary mb-5 fw-bold text-decoration-underline" style="font-size: 2rem;">Registered Users</h3>
        <div class="table-responsive border rounded p-3 shadow-sm" v-if ="users.length">
            <div class="d-flex justify-content-end">
                <button
                    class="btn btn-success"
                    @click="exportToCSV"
                    :disabled="loading || submitting "
                    title="Export all users to CSV"
                >
                    <i class="bi bi-download"></i>
                </button>
            </div>
            <table class="table table-striped table-bordered text-center align-middle">
                <thead>
                    <tr>
                        <th scope="col">ID</th>
                        <th scope="col">Username</th>
                        <th scope="col">Email</th>
                        <th scope="col">Address</th>
                        <th scope="col">Pin Code</th>
                        <th scope="col">Current Spot</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="user in users" :key="user.id">
                        <td>{{ user.id }}</td>
                        <td>{{ user.username }}</td>
                        <td>{{ user.email }}</td>
                        <td>{{ user.address }}</td>
                        <td>{{ user.pin_code }}</td>
                        <td>
                            <template v-if="user.spots && user.spots.length">
                                <span v-for="spot in user.spots" :key="spot" class="badge bg-success me-1 mb-1">{{ spot }}</span>
                            </template>
                            <span v-else class="text-muted">No spots</span>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
        <div v-else class="text-center mt-4">
            <div class="spinner-border text-primary" role="status"></div>
            <p class="mt-3">Loading users...</p>
        </div>
        </div>
</template>

<script>
import axios from 'axios';
import { API_BASE_URL } from '@/config';
import AdminLayout from '@/layouts/AdminLayout.vue';

export default {
    name: 'UserView',
    components: {
        AdminLayout    
    },
    data() {
        return {
            users: [],
        };
    },
    mounted() {
        this.fetchUsers();
    },
    methods: {
        fetchUsers() {
            axios.get(`${API_BASE_URL}/admin/get_users`, {
                headers: {
                    Authorization: 'Bearer ' + localStorage.getItem('token')
                },
            }).then((res) => {
                if (res.data.success) {
                    this.users = res.data.data;
                }else {
                    console.error('Backend returned failure:', res.data.message);
                    }
                })
                .catch((err) => {
                    console.error('Failed to fetch users:', err);
                    alert('Error fetching users. Please check your connection or login again.');
                }); 
        },
        async exportToCSV() {
            try {
                const headers = {
                    Authorization: 'Bearer ' + localStorage.getItem('token')
                }

                // Step 1: Start CSV export task
                const getUserInit = await fetch(`${API_BASE_URL}/admin/getUserInit`, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json',
                    ...headers
                }
                });

                if (!getUserInit.ok) {
                const errorData = await getUserInit.json();
                throw new Error(errorData.error || 'Failed to start CSV export task.');
                }

                const { taskId } = await getUserInit.json();
                console.log("taskId",taskId)
                const result = setInterval(async ()=>{
                    const downloadUrl = `${API_BASE_URL}/admin/dusersownloadUsers?taskId=${taskId}`;
                    await fetch(downloadUrl)

                    window.location.href =  `${API_BASE_URL}/admin/downloadUsers?taskId=${taskId}`;

                    clearInterval(result);
                },2000)
            } catch (err) {
                console.error('Export error:', err);
                error.value = err.message || 'Export failed.';
                setTimeout(() => { error.value = ''; }, 3000);
            }
        }
    },
};
</script>