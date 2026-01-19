use Kanban_db

db.users.insertMany([
  {
    _id: ObjectId("65a7f0a1f0a1f0a1f0a1f0a1"),
    email: "ana@mail.com",
    username: "ana",
    hashed_password: "$2b$12$EXAMPLE_HASH_ANA",
    role: "user",
    is_active: true,
    created_at: new Date("2026-01-15T10:00:00Z")
  },
  {
    _id: ObjectId("65a7f0a1f0a1f0a1f0a1f0a2"),
    email: "luis@mail.com",
    username: "luis",
    hashed_password: "$2b$12$EXAMPLE_HASH_LUIS",
    role: "user",
    is_active: true,
    created_at: new Date("2026-01-15T10:05:00Z")
  },
  {
    _id: ObjectId("65a7f0a1f0a1f0a1f0a1f0a3"),
    email: "admin@mail.com",
    username: "admin",
    hashed_password: "$2b$12$EXAMPLE_HASH_ADMIN",
    role: "admin",
    is_active: true,
    created_at: new Date("2026-01-15T10:10:00Z")
  }
])


db.card.insertMany([
  {
    "title": "Configurar FastAPI + Mongo",
    "description": "Crear conexión y probar ping",
    "status": "todo",
    "labels": ["backend", "setup"],
    "owner_id": { "$oid": "65a7f0a1f0a1f0a1f0a1f0a1" },
    "created_at": { "$date": "2026-01-15T11:00:00Z" },
    "updated_at": { "$date": "2026-01-15T11:00:00Z" }
  },
  {
    "title": "Crear endpoints CRUD de cards",
    "description": "POST/GET/PUT/DELETE",
    "status": "doing",
    "labels": ["backend", "crud"],
    "owner_id": { "$oid": "65a7f0a1f0a1f0a1f0a1f0a1" },
    "created_at": { "$date": "2026-01-15T11:05:00Z" },
    "updated_at": { "$date": "2026-01-15T11:05:00Z" }
  },
  {
    "title": "Login con JWT",
    "description": "Token access, proteger rutas",
    "status": "todo",
    "labels": ["auth", "security"],
    "owner_id": { "$oid": "65a7f0a1f0a1f0a1f0a1f0a2" },
    "created_at": { "$date": "2026-01-15T11:10:00Z" },
    "updated_at": { "$date": "2026-01-15T11:10:00Z" }
  },
  {
    "title": "Filtros en GET /cards",
    "description": "status, label, search, paginación",
    "status": "done",
    "labels": ["api", "query"],
    "owner_id": { "$oid": "65a7f0a1f0a1f0a1f0a1f0a3" },
    "created_at": { "$date": "2026-01-15T11:15:00Z" },
    "updated_at": { "$date": "2026-01-15T11:30:00Z" }
  }
]
)

db.users.insertMany([
  {
    _id: ObjectId("65a7f0a1f0a1f0a1f0a1f0a1"),
    email: "ana@mail.com",
    username: "ana",
    hashed_password: "$2b$12$EXAMPLE_HASH_ANA",
    role: "user",
    is_active: true,
    created_at: new Date("2026-01-15T10:00:00Z")
  },
  {
    _id: ObjectId("65a7f0a1f0a1f0a1f0a1f0a2"),
    email: "luis@mail.com",
    username: "luis",
    hashed_password: "$2b$12$EXAMPLE_HASH_LUIS",
    role: "user",
    is_active: true,
    created_at: new Date("2026-01-15T10:05:00Z")
  },
  {
    _id: ObjectId("65a7f0a1f0a1f0a1f0a1f0a3"),
    email: "admin@mail.com",
    username: "admin",
    hashed_password: "$2b$12$EXAMPLE_HASH_ADMIN",
    role: "admin",
    is_active: true,
    created_at: new Date("2026-01-15T10:10:00Z")
  }
])
{
  acknowledged: true,
  insertedIds: {
    '0': ObjectId('65a7f0a1f0a1f0a1f0a1f0a1'),
    '1': ObjectId('65a7f0a1f0a1f0a1f0a1f0a2'),
    '2': ObjectId('65a7f0a1f0a1f0a1f0a1f0a3')
  }
}
db.users.find().pretty()
db.users.countDocuments()
