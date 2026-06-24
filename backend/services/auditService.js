const Audit = require("../model/auditModel.js");

class AuditService {
    async logMessage(message, data){
        try {
            const log = new Audit({
                message,
                data
            });
            await log.save();
            return log;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }
    async getLogs(){
        try {
            const logs = await Audit.find();
            return logs;
        } catch (error) {
            console.log(error.message);
            return  {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }
}

module.exports = new AuditService();
