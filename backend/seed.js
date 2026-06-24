const mongoose = require("mongoose");
const { faker } = require("@faker-js/faker");

const User = require("./model/userModel");
const Order = require("./model/orderModel");
const Ticket = require("./model/ticketModel");
const Refund = require("./model/refundModel");
const AuditLog = require("./model/auditModel");

mongoose
  .connect("mongodb://127.0.0.1:27017/AIOps")
  .then(() => console.log("MongoDB Connected"))
  .catch((err) => console.log(err));

async function seedDatabase() {
  try {
    // Clear existing data
    await User.deleteMany({});
    await Order.deleteMany({});
    await Ticket.deleteMany({});
    await Refund.deleteMany({});
    await AuditLog.deleteMany({});

    console.log("Old Data Deleted");

    const users = [];

    /* =====================
       USERS
    ===================== */

    for (let i = 0; i < 50; i++) {
      users.push({
        name: faker.person.fullName(),
        email: faker.internet.email(),
        role: faker.helpers.arrayElement([
          "customer",
          "support",
          "admin",
        ]),
      });
    }

    const createdUsers = await User.insertMany(users);

    console.log(`${createdUsers.length} Users Created`);

    const orders = [];

    /* =====================
       ORDERS
    ===================== */

    for (let i = 0; i < 100; i++) {
      orders.push({
        userId: faker.helpers.arrayElement(createdUsers)._id,
        amount: faker.number.int({
          min: 100,
          max: 10000,
        }),
        status: faker.helpers.arrayElement([
          "pending",
          "processing",
          "completed",
          "cancelled",
        ]),
        createdAt: faker.date.recent(),
      });
    }

    const createdOrders = await Order.insertMany(orders);

    console.log(`${createdOrders.length} Orders Created`);

    const tickets = [];

    /* =====================
       TICKETS
    ===================== */

    for (let i = 0; i < 60; i++) {
      tickets.push({
        userId: faker.helpers.arrayElement(createdUsers)._id,
        title: faker.commerce.productName(),
        description: faker.lorem.paragraph(),
        status: faker.helpers.arrayElement([
          "open",
          "in_progress",
          "resolved",
          "closed",
        ]),
        category: faker.helpers.arrayElement([
          "payment",
          "refund",
          "technical",
          "delivery",
          "other",
        ]),
      });
    }

    const createdTickets = await Ticket.insertMany(tickets);

    console.log(`${createdTickets.length} Tickets Created`);

    const refunds = [];

    /* =====================
       REFUNDS
    ===================== */

    for (let i = 0; i < 30; i++) {
      refunds.push({
        orderId: faker.helpers.arrayElement(createdOrders)._id,
        amount: faker.number.int({
          min: 50,
          max: 5000,
        }),
        approved: faker.datatype.boolean(),
        reason: faker.lorem.sentence(),
      });
    }

    const createdRefunds = await Refund.insertMany(refunds);

    console.log(`${createdRefunds.length} Refunds Created`);

    const logs = [];

    /* =====================
       AUDIT LOGS
    ===================== */

    for (let i = 0; i < 100; i++) {
      logs.push({
        ticketId: faker.helpers.arrayElement(createdTickets)._id,
        action: faker.helpers.arrayElement([
          "Ticket Created",
          "Ticket Assigned",
          "Status Updated",
          "Refund Requested",
          "Refund Approved",
        ]),
        performedBy: faker.helpers.arrayElement(createdUsers)._id,
        timestamp: faker.date.recent(),
      });
    }

    const createdLogs = await AuditLog.insertMany(logs);

    console.log(`${createdLogs.length} Audit Logs Created`);

    console.log("Database Seeded Successfully ✅");

    mongoose.connection.close();
  } catch (err) {
    console.log(err);
    mongoose.connection.close();
  }
}

seedDatabase();