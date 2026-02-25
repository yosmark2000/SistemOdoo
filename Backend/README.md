# 🦷 SISTEMA DE GESTIÓN ODONTOLÓGICA - BACKEND

Sistema integral para la administración de consultorios dentales, desarrollado con FastAPI y MySQL. Gestiona pacientes, citas, tratamientos, historias clínicas y reportes.

## 📋 TABLA DE CONTENIDO
- [Tecnologías](#-tecnologías)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Requisitos Previos](#-requisitos-previos)
- [Instalación](#-instalación)
- [Configuración](#-configuración)
- [Ejecución](#-ejecución)
- [Base de Datos](#-base-de-datos)
- [Endpoints de la API](#-endpoints-de-la-api)
- [Autenticación](#-autenticación)
- [Módulos Principales](#-módulos-principales)
- [HU-04: Registro de Tratamientos](#-hu-04-registro-de-tratamientos)
- [Contribución](#-contribución)
- [Licencia](#-licencia)

## 🚀 TECNOLOGÍAS

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **FastAPI** | 0.104+ | Framework web de alto rendimiento |
| **Uvicorn** | 0.24+ | Servidor ASGI |
| **SQLAlchemy** | 2.0+ | ORM para base de datos |
| **MySQL** | 8.0+ | Base de datos relacional |
| **Pydantic** | 2.5+ | Validación de datos y schemas |
| **JWT** | - | Autenticación basada en tokens |
| **Bcrypt** | - | Hashing de contraseñas |

## 📁 ESTRUCTURA DEL PROYECTO
Backend/
├── app/ # Núcleo de la aplicación
│ ├── init.py
│ ├── main.py # Punto de entrada - configura FastAPI
│ ├── config.py # Configuración (variables de entorno)
│ ├── database.py # Conexión a MySQL y sesiones
│ ├── auth.py # Funciones de autenticación
│ │
│ ├── models/ # 📊 Modelos SQLAlchemy (tablas BD)
│ │ ├── init.py
│ │ ├── roles.py # Roles de usuario (Secretaria, Doctor)
│ │ ├── usuarios.py # Usuarios del sistema
│ │ ├── empleados.py # Datos de empleados
│ │ ├── permisos.py # Permisos del sistema
│ │ ├── pacientes.py # Pacientes
│ │ ├── solicitudes.py # Solicitudes de cita
│ │ ├── notificaciones.py # Notificaciones del sistema
│ │ ├── servicios.py # Servicios odontológicos
│ │ ├── citas.py # Citas programadas
│ │ ├── historias.py # Historias clínicas
│ │ ├── tratamientos.py # Tratamientos realizados (HU-04)
│ │ ├── pagos.py # Pagos y facturación
│ │ └── reportes.py # Reportes generados
│ │
│ ├── schemas/ # 📝 Schemas Pydantic (validación)
│ │ ├── init.py
│ │ ├── auth.py # Login, token, etc.
│ │ ├── usuarios.py # Crear/editar usuarios
│ │ ├── roles.py # CRUD roles
│ │ ├── empleados.py # Datos de empleados
│ │ ├── permisos.py # Permisos y asignaciones
│ │ ├── pacientes.py # Datos de pacientes
│ │ ├── solicitudes.py # Solicitudes de cita
│ │ ├── notificaciones.py # Notificaciones
│ │ ├── servicios.py # Servicios odontológicos
│ │ ├── citas.py # Citas y detalles
│ │ ├── historias.py # Historias clínicas
│ │ ├── tratamientos.py # Tratamientos
│ │ ├── pagos.py # Pagos
│ │ ├── reportes.py # Reportes
│ │ └── dashboard.py # Datos del dashboard
│ │
│ ├── routers/ # 🚦 Endpoints de la API
│ │ ├── init.py
│ │ ├── auth.py # /auth/* (login, logout, me)
│ │ ├── usuarios.py # /usuarios/*
│ │ ├── roles.py # /roles/*
│ │ ├── empleados.py # /empleados/*
│ │ ├── permisos.py # /permisos/*
│ │ ├── pacientes.py # /pacientes/*
│ │ ├── solicitudes.py # /solicitudes/*
│ │ ├── notificaciones.py # /notificaciones/*
│ │ ├── servicios.py # /servicios/*
│ │ ├── citas.py # /citas/*
│ │ ├── historias.py # /historias/*
│ │ ├── tratamientos.py # /tratamientos/* (HU-04)
│ │ ├── pagos.py # /pagos/*
│ │ ├── reportes.py # /reportes/*
│ │ └── dashboard.py # /dashboard/*
│ │
│ └── core/ # ⚙️ Funcionalidades centrales
│ ├── init.py
│ ├── security.py # JWT, hash de contraseñas
│ ├── dependencies.py # Dependencias (usuario actual)
│ └── permissions.py # Sistema de permisos
│
├── .env # 🔐 Variables de entorno
├── requirements.txt # 📦 Dependencias del proyecto
└── run.py # 🚀 Script de ejecución 


## 📋 REQUISITOS PREVIOS

- **Python** 3.10 o superior
- **MySQL** 8.0 o superior
- **pip** (gestor de paquetes de Python)
- **Git** (opcional, para control de versiones)

## 🔧 INSTALACIÓN

### 1. Clonar el repositorio
```bash
git clone <uhttps://github.com/yosmark2000/SistemOdoo.git>
cd Backend
