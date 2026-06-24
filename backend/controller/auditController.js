const auditService = require("../services/auditService.js");

class AuditController {
    async logMessage(req, res){
        try {
            const {message, data} = req.body;
            const log = await auditService.logMessage(message, data);
            if (!log){
                return res.status(404).json({
                    success : false,
                    message : "Log not found"
                });
            }
            return res.status(200).json({
                success : true,
                message : "Log created successfully",
                log
            });
        } catch (error) {
            console.log(error.message);
            return res.status(500).json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }
    async getLogs(req, res){
        try {
            const logs = await auditService.getLogs();
            if (!logs){
                return res.status(404).json({
                    success : false,
                    message : "Logs not found"
                });
            }
            return res.status(200).json({
                success : true,
                message : "Logs fetched successfully",
                logs
            });
        } catch (error) {
            console.log(error.message);
            return res.status(500).json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }
}

module.exports = new AuditController();
