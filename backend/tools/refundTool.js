const refundService = require("../services/refundService.js");

class RefundTool {
    async createRefund(orderId, reason, amount){
        try {
            const refund = await refundService.createRefund(orderId, reason, amount);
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

module.exports = new RefundTool();