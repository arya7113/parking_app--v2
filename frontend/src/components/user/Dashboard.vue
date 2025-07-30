<template>
  <UserLayout />
    <div class="container mt-4">
    <h2 class="text-center text-primary mb-4">Recent Parking History</h2>
    
    <div v-if="reservations.length">
        <table class="table table-bordered shadow">
            <thead class="table-secondary">
                <tr>
                    <th scope="col">ID</th>
                    <th scope="col">Location</th>
                    <th scope="col">Vehicle No</th>
                    <th scope="col">Parked At</th>
                    <th scope="col">Parked Out At</th>
                    <th scope="col">Amount Paid</th>
                    <th scope="col">Action</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="r in reservations" :key="r.id">
                    <td>{{ r.id }}</td>
                    <td>{{ r.lot_location || 'N/A' }}</td>
                    <td>{{ r.vehicle_number }}</td>
                    <td>{{ formatDateTime(r.parking_in_time) }}</td>
                    <td>{{ formatDateTime(r.parking_out_time) || 'N/A' }}</td>
                    <td>{{ r.total_amount || '0.00' }}</td>
                    <td>
                        <button
                            v-if="r.status === 'active'"
                            @click="releaseSpot(r.id)"
                            class="btn btn-danger btn-sm"
                        >
                            Release
                        </button>
                        <span v-else class="btn btn-success btn-sm disabled">Parked Out</span>
                    </td>
                </tr>
            </tbody>
        </table>
    </div>
    <p class="text-muted text-center" v-else >No reservations yet.</p>

    <hr class="my-5" />

    <h2 class="text-center text-primary mb-4">Book a New Parking Spot</h2>

    <div v-if="lots.length">
        <table class="table table-bordered shadow">
            <thead class="table-secondary">
                <tr>
                    <th scope="col">Lot ID</th>
                    <th scpoe="col">Location</th>
                    <th scope="col">Address</th>
                    <th scope="col">Available Spot</th>
                    <th scope="col">Price Per Hour</th>
                    <th scope="col">Action</th>
                </tr>
            </thead>
            <tbody>
              
                <tr v-for="lot in lots" :key="lot.id">
                    <td>{{ lot.id }}</td>
                    <td>{{ lot.location_name }}</td>
                    <td>{{ lot.address }}</td>
                    <td>{{ lot.available_spots }}</td>
                    <td>{{ lot.price_per_hour }}</td>
                    <td>
                        <button
                            v-if="lot.available_spots > 0"
                            @click="openBookingModal(lot)"
                            class="btn btn-primary btn-sm"
                        >
                            Book
                        </button>
                        <button class="btn btn-outline-secondary btn-sm" disabled v-else>No Spots</button>
                    </td>
                </tr>
            </tbody>
        </table>
    </div> 
    <p class="text-muted text-center" v-else >No lots available.</p>  
    </div>
</template>


<script>
import axios from "axios";
import { API_BASE_URL } from "@/config";
import UserLayout from "@/layouts/UserLayout.vue";

export default {
  name: "UserDashboard",
  components: {
    UserLayout,
  },
  data() {
    return {
      reservations: [],
      lots: [],
    };
  },
  methods: {
    async fetchData() {
      try {
        const token = localStorage.getItem("token");

        const [res1, res2] = await Promise.all([
          axios.get(`${API_BASE_URL}/user/reservation`, { headers: { Authorization: `Bearer ${token}` } }),
          axios.get(`${API_BASE_URL}/user/get_lots`, { headers: { Authorization: `Bearer ${token}` } }),
        ]);

        this.reservations = res1.data.data || [];
        this.lots = res2.data.data || [];
      } catch (err) {
        console.error("Error loading data:", err);
      }
    },
    async releaseSpot(id) {
      this.$router.push(`/user/release_spot/${id}`);
    },
    async openBookingModal(lot) {
        this.$router.push(`/user/book_spot/${lot.id}`);
      },
    formatDateTime(datetimeStr) {
      if (!datetimeStr) return "N/A";
      const dt = new Date(datetimeStr);
      return isNaN(dt)
        ? "N/A"
        : dt.toLocaleString("en-IN", {
            year: "numeric",
            month: "short",
            day: "numeric",
            hour: "2-digit",
            minute: "2-digit",
          });
    },
  },
  mounted() {
    this.fetchData();
  },
};
</script>