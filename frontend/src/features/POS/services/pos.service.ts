import api from '../../../core/api'

export interface Product {
    id: number
    name: string
    description?: string
    price: number
    stock: number
    image_url?: string
    is_active: boolean
}

export interface Sale {
    id: number
    product_id: number
    quantity: number
    total_price: number
    sale_date: string
    seller_id: number
}

export const PosService = {
    async getProducts() {
        const response = await api.get('/pos/products')
        return response.data as Product[]
    },

    async createProduct(productData: Omit<Product, 'id' | 'is_active'>) {
        const response = await api.post('/pos/products', productData)
        return response.data as Product
    },

    async executeSale(saleData: Omit<Sale, 'id' | 'total_price' | 'sale_date' | 'seller_id'>) {
        const response = await api.post('/pos/sales', saleData)
        return response.data as Sale
    }
}
