import { defineStore } from 'pinia'
import { MembershipService, type MembershipType, type Payment } from '../services/membership.service'

export const useMembershipStore = defineStore('memberships', {
    state: () => ({
        types: [] as MembershipType[],
        clientPayments: [] as Payment[],
        isLoading: false,
        error: null as string | null
    }),
    actions: {
        async fetchTypes() {
            this.isLoading = true
            this.error = null
            try {
                this.types = await MembershipService.getTypes()
            } catch (err: any) {
                this.error = 'Error al cargar los tipos de membresía.'
            } finally {
                this.isLoading = false
            }
        },

        async addPayment(paymentData: Omit<Payment, 'id' | 'payment_date' | 'valid_until' | 'recorded_by_id'>) {
            this.isLoading = true
            try {
                const newPayment = await MembershipService.registerPayment(paymentData)
                this.clientPayments.unshift(newPayment) // Add to top of local list
                return true
            } catch (err: any) {
                this.error = err.response?.data?.detail || 'Error al procesar el pago'
                return false
            } finally {
                this.isLoading = false
            }
        },

        async fetchClientHistory(clientId: number) {
            this.isLoading = true
            try {
                this.clientPayments = await MembershipService.getClientPayments(clientId)
            } catch (err: any) {
                this.error = 'Error al historial de pagos del cliente'
            } finally {
                this.isLoading = false
            }
        }
    }
})
