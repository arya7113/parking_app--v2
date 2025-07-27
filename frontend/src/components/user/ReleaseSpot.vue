<template>
  <div class="container mt-4">
    <h2 class="mb-4">Release Parking Spot</h2>

    <div v-if="releaseData" class="card p-4 shadow rounded">
      <p><strong>Vehicle Number:</strong> {{ releaseData.vehicle_number }}</p>
      <p><strong>Parking In:</strong> {{ releaseData.parking_in_time }}</p>
      <p><strong>Parking Out:</strong> {{ releaseData.parking_out_time }}</p>
      <p><strong>Total Amount:</strong> ₹{{ releaseData.total_amount }}</p>


      <div class="d-flex justify-content-between align-items-center mb-2">
        <button type="button" @click="cancelRelease" class="btn btn-secondary">Cancel</button>
        <button type="submit" class="btn btn-danger" @click="confirmRelease">Confirm Release</button>
      </div>

    </div>

    <div v-else class="text-muted">
      Loading reservation details...
    </div>
  </div>
</template>

<script>
import axios from 'axios'
import { API_BASE_URL } from '@/config'

export default {
  name: 'ReleaseSpot',
  data() {
    return {
      releaseData: null
    }
  },
  mounted() {
    this.fetchReleaseDetails()
  },
  methods: {
    async fetchReleaseDetails() {
      const reservationId = this.$route.params.id
      try {
        const response = await axios.get(`${API_BASE_URL}/user/release_spot/${reservationId}`, {
          headers: {
            Authorization: `Bearer ${localStorage.getItem('token')}`
          }
        })
        if (response.data.success) {
          this.releaseData = response.data.data
        } else {
          alert(response.data.message || 'Failed to load data')
        }
      } catch (error) {
        console.error('Fetch release error:', error)
        alert('Error fetching release info')
      }
    },

    cancelRelease() {
      this.$router.push('/user/dashboard')
    },

    async confirmRelease() {
      const reservationId = this.$route.params.id
      try {
        const response = await axios.post(`${API_BASE_URL}/user/release_spot/${reservationId}`, {}, {
          headers: {
            Authorization: `Bearer ${localStorage.getItem('token')}`
          }
        })
        if (response.data.success) {
          alert('Spot released successfully!')
          this.$router.push('/user/dashboard') // redirect
        } else {
          alert(response.data.message || 'Failed to release')
        }
      } catch (error) {
        console.error('Confirm release error:', error)
        alert('Error releasing spot')
      }
    }
  }
}
</script>
