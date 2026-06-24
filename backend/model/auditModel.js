const mongoose = require("mongoose");
const {Schema} = mongoose;

const auditSchema = new Schema({
    ticketId : {
        type : String, 
        ref : "Ticket",
        required : true
    },
    action : {
        type : String,
        required : true
    },
    performedBy : {
        type : Schema.Types.ObjectId,
        ref : "User"
    },
    timestamp : {
        type : Date,
        default : Date.now
    }
}, {timestamps : false});

module.exports = mongoose.model("AuditLog", auditSchema);