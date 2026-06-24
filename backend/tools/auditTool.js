const auditModel = require("../models/auditModel.js");

class AuditTool {
    async createAudit(action, ticketId, performedBy = "Agent") {
        try {
            const audit = await auditModel.create({
                action,
                ticketId,
                performedBy
            });
            return audit;
        } catch (error) {
            console.log(error.message);
            return {
                success: false,
                message: "Internal server error",
                error: error.message
            };
        }
    }

    async getAuditLogs() {
        try {
            const audits = await auditModel.find().sort({ createdAt: -1 });
            return audits;
        } catch (error) {
            console.log(error.message);
            return {
                success: false,
                message: "Internal server error",
                error: error.message
            };
        }
    }
}

module.exports = new AuditTool();