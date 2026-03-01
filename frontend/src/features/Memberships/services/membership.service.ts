import api from '../../../core/api'

export interface MembershipType {
    id: number
    name: string
    description?: string
    price: number
    duration_days: number
    is_active: boolean
}

export interface Payment {
    id: number
    client_id: number
    membership_type_id: number
    amount_paid: number
    payment_date: string
    valid_until: string
    notes?: string
    recorded_by_id: number
}

export const MembershipService = {
    async getTypes() {
        const response = await api.get('/memberships/types')
        return response.data as MembershipType[]
    },

    async createType(typeData: Omit<MembershipType, 'id' | 'is_active'>) {
        const response = await api.post('/memberships/types', typeData)
        return response.data as MembershipType
    },

    async registerPayment(paymentData: Omit<Payment, 'id' | 'payment_date' | 'valid_until' | 'recorded_by_id'>) {
        const response = await api.post('/memberships/payments', paymentData)
        return response.data as Payment
    },

    async getClientPayments(clientId: number) {
        const response = await api.get(`/memberships/payments/client/${clientId}`)
        return response.data as Payment[]
    }
}
