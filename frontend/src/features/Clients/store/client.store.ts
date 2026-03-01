import { defineStore } from 'pinia'
import { ClientService, type Client } from '../services/client.service'

export const useClientStore = defineStore('clients', {
    state: () => ({
        clients: [] as Client[],
        isLoading: false,
        error: null as string | null
    }),
    actions: {
        async fetchClients() {
            this.isLoading = true
            this.error = null
            try {
                this.clients = await ClientService.getAll()
            } catch (err: any) {
                this.error = 'Error al cargar los clientes.'
            } finally {
                this.isLoading = false
            }
        },
        async addClient(clientData: Omit<Client, 'id' | 'is_active'>) {
            this.isLoading = true
            try {
                const newClient = await ClientService.create(clientData)
                this.clients.push(newClient)
                return true
            } catch (err: any) {
                this.error = err.response?.data?.detail || 'Error al crear cliente'
                return false
            } finally {
                this.isLoading = false
            }
        }
    }
})
