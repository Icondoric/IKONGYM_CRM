import { defineStore } from 'pinia'
import { PosService, type Product } from '../services/pos.service'

export interface CartItem {
    product: Product
    quantity: number
}

export const usePosStore = defineStore('pos', {
    state: () => ({
        products: [] as Product[],
        cart: [] as CartItem[],
        isLoading: false,
        error: null as string | null
    }),
    getters: {
        cartTotal: (state) => {
            return state.cart.reduce((total, item) => total + (item.product.price * item.quantity), 0)
        }
    },
    actions: {
        async fetchProducts() {
            this.isLoading = true
            this.error = null
            try {
                this.products = await PosService.getProducts()
            } catch (err: any) {
                this.error = 'Error al cargar el inventario.'
            } finally {
                this.isLoading = false
            }
        },

        addToCart(product: Product) {
            if (product.stock <= 0) return

            const existingItem = this.cart.find(item => item.product.id === product.id)
            if (existingItem) {
                if (existingItem.quantity < product.stock) {
                    existingItem.quantity++
                }
            } else {
                this.cart.push({ product, quantity: 1 })
            }
        },

        removeFromCart(productId: number) {
            this.cart = this.cart.filter(item => item.product.id !== productId)
        },

        clearCart() {
            this.cart = []
            this.error = null
        },

        async checkout() {
            if (this.cart.length === 0) return false

            this.isLoading = true
            this.error = null

            try {
                // Petición de compra individual (O batch en el futuro)
                for (const item of this.cart) {
                    await PosService.executeSale({
                        product_id: item.product.id,
                        quantity: item.quantity
                    })
                }

                // Refrescar inventario del servidor
                await this.fetchProducts()
                this.clearCart()
                return true
            } catch (err: any) {
                this.error = err.response?.data?.detail || 'Error en la transacción de cobro.'
                return false
            } finally {
                this.isLoading = false
            }
        }
    }
})
