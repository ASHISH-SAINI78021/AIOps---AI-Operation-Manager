const Refund = require("../model/refundModel.js");
const Order = require("../model/orderModel.js");

class RefundService {
    async createRefund(orderId, reason, amount){
        try {
            const refund = await Refund.create({
                orderId,
                reason,
                amount, 
                status : "approved"
            });
            return refund;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }

    async getRefund(id){
        try {
            const refund = await Refund.findById(id);
            return refund;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }

    async getRefundsByUserId(userId){
        try {
            // First find all orders for the user
            const orders = await Order.find({ userId });
            const orderIds = orders.map(o => o._id);
            // Then find all refunds for those orders
            const refunds = await Refund.find({ orderId: { $in: orderIds } });
            return refunds;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }

    async updateRefund(id, status){
        try {
            const refund = await Refund.findByIdAndUpdate(id, {status}, {new: true});
            return refund;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }
}

module.exports = new RefundService();