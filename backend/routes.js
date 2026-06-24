const express = require("express");
const router = express.Router();
const {getOrder, getOrdersByUserId} = require("./controller/orderController.js");
const {createRefund, getRefund, updateRefund, getRefundsByUserId} = require("./controller/refundController.js");
const {createTicket, updateTicket, getTickets, getTicketsByUserId} = require("./controller/ticketController.js");
const {logMessage, getLogs} = require("./controller/auditController.js");

router.get("/", (req, res) => {
    res.send("Hello World!");
});

router.get("/orders/:id", getOrder);
router.get("/orders/user/:userId", getOrdersByUserId);
router.post("/refund", createRefund);
router.get("/refund/:id", getRefund);
router.get("/refund/user/:userId", getRefundsByUserId);
router.patch("/refund/:id", updateRefund);
router.post("/ticket", createTicket);
router.patch("/ticket/:id", updateTicket);
router.get("/tickets", getTickets);
router.get("/tickets/user/:userId", getTicketsByUserId);
router.post("/log", logMessage);
router.get("/logs", getLogs);

module.exports = router;