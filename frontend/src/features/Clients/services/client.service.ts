import api from '../../../core/api'

export interface Client {
    id: number
    dni: string
    first_name: string
    last_name: string
    phone?: string
    email?: string
    birth_date: string
    photo_url?: string
    is_active: boolean
}

export const ClientService = {
    async getAll() {
        const response = await api.get('/clients')
        return response.data as Client[]
    },

    async create(client: Omit<Client, 'id' | 'is_active'>) {
        const response = await api.post('/clients', client)
        return response.data as Client
    },

    async update(id: number, data: Partial<Client>) {
        const response = await api.put(`/clients/${id}`, data)
        return response.data as Client
    },

    async delete(id: number) {
        const response = await api.delete(`/clients/${id}`)
        return response.data as Client
    }
}
