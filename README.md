<div align="center">

<img src="assets/images/others/upc-logo.png" alt="UPC Logo" width="150px">

**Universidad Peruana de Ciencias Aplicadas**

Carrera de Ingeniería de Software

Ciclo 202620

**1ASI0730 · Aplicaciones Web**

NRC **8074**

Docente: **Sánchez Ponce, Alex Humberto**

## Informe de Trabajo Final

Startup: **Mobvite**

Producto: **Vitalita**

**Integrantes**

|   Código   |         Apellidos y Nombres          |
| :--------: | :----------------------------------: |
| U20241E321 | Espinoza Lopez, Paul Alexandro Angel |
| U20231D637 |     Navarro Chang, Alicia Avril      |
| U20221C448 |       Roque Tello, Jack Eddie        |
| U202220648 |     Videla Ventura, Jorge Joseph     |
| U20241D945 |    Yanac Flores, Gabriel Stefano     |

**Octubre 2026**

</div>

# Registro de Versiones del Informe

| Versión | Fecha      | Autor                         | Descripción de modificación                                                                                                                                                                              |
| ------- | ---------- | ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| v0.1.0  | 2026-09-01 | Espinoza Lopez, Paul          | Estructura inicial del documento.                                                                                                                                                                        |
| v0.2.0  | 2026-09-10 | Todos                         | Capítulos I a IV y Sprint 1 para AV1.                                                                                                                                                                    |
| v1.0.0  | 2026-09-18 | Todos                         | Entrega AV1.                                                                                                                                                                                             |
| v1.1.0  | 2026-09-28 | Navarro Chang, Alicia Avril   | Corrección de la carátula, potencial demográfico de los segmentos y precios del benchmark según retroalimentación de AV1.                                                                                |
| v1.2.0  | 2026-09-29 | Roque Tello, Jack Eddie       | Sprint 2, Separación de Technical Stories y nuevas User Stories.                                                                                                                                         |
| v1.3.0  | 2026-09-30 | Gabriel Stefano, Yanac Flores | Diagramas generales de clases y de base de datos; actualización de proveedores externos.                                                                                                                 |
| v1.4.0  | 2026-10-02 | Videla Ventura, Jorge Joseph  | división de historias de 8 SP, conclusiones, bibliografía y anexos.                                                                                                                                      |
| v1.5.0  | 2026-10-04 | Todos                         | Desarrollo frontend de Vitalita                                                                                                                                                                          |
| v2.0.0  | 2026-10-05 | Todos                         | Entrega TB1.                                                                                                                                                                                             |
| v2.1.0  | 2026-11-13 | Todos                         | Despliegue público del backend en Render, persistencia en TiDB Cloud y documentación de Swagger/OpenAPI.                                                                                                 |
| v3.0.0  | 2026-11-13 | Todos                         | Entrega AV2.                                                                                                                                                                                             |
| v3.1.0  | 2026-11-26 | Navarro Chang, Alicia Avril   | Conclusiones, recomendaciones y bibliografía en APA; numeración de figuras, tabla de contenido y corrección de encabezados; adopción de GitFlow (develop y pull requests) en el repositorio del informe. |
| v3.2.0  | 2026-11-30 | Todos                         | Sprint 4, evaluación heurística, Video About-the-Product y About-the-Team, y actualización de Software Configuration Management.                                                                         |
| v4.0.0  | 2026-12-02 | Todos                         | Entrega TB2.                                                                                                                                                                                             |

---

# Project Report Collaboration Insights

**Repositorio del informe:** [https://github.com/Mobvite/Vitalita-Report](https://github.com/Mobvite/Vitalita-Report)

El informe se elabora como Docs-as-Code en Markdown y aplica Conventional Commits. Hasta AV2 los aportes se integraban directamente en la rama `main`. A partir de TB2, atendiendo la retroalimentación de AV2, el repositorio sigue GitFlow: la rama `develop` concentra el trabajo en curso, cada cambio se desarrolla en una rama `docs/*`, `fix/*` o `chore/*` creada desde `develop` y se integra mediante un pull request, y la versión entregada se publica en `main` al cerrar la entrega. Así cada aporte queda asociado a su autor, a su rama y a su revisión.

### AV1

Para AV1 el equipo distribuyó los Capítulos I a IV y la sección del Sprint 1. La consolidación final estuvo a cargo de Paul Alexandro Espinoza Lopez, quien revisó la coherencia entre secciones antes de la entrega.

![Contributors AV1](assets/images/others/contributors1.png)

_Figura 1. Contributors del repositorio del informe durante AV1._

### TB1

Para TB1 el equipo corrigió los artefactos observados en AV1 y documentó el Sprint 2. Alicia Navarro incorporó las correcciones de AV1 en la carátula, el potencial demográfico de los segmentos y los precios del benchmark. Jack Roque documentó el Sprint 2, separó las Technical Stories e incorporó las nuevas User Stories. Gabriel Yanac elaboró los diagramas generales de clases y de base de datos y actualizó los proveedores externos. Jorge Videla dividió las historias de 8 Story Points y consolidó las conclusiones, la bibliografía y los anexos. La sección de desarrollo del frontend fue elaborada por todo el equipo.

![Contributors TB1](assets/images/others/contributors-tb1.png)

_Figura 2. Contributors del repositorio del informe durante TB1._

![Commits TB1](assets/images/others/commits-report-tb1.png)

_Figura 3. Actividad de commits del repositorio del informe durante TB1._

### AV2

Para AV2 el equipo documentó el Sprint 3, centrado en el RESTful API: su despliegue público en Render, la persistencia en TiDB Cloud y la documentación de los endpoints con OpenAPI.

### TB2

Para TB2 el equipo adoptó GitFlow en el repositorio del informe y documentó el Sprint 4. Los aportes de cada integrante, según el `git log` de los cuatro repositorios desde el 26/11/2026, fueron los siguientes:

| Integrante     | Aportes en TB2                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Commits desde el 26/11/2026                                                                |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Jack Roque     | Implementó en Vitalita API los recursos restantes de Monitoring (Medication Administrations, Medical Appointments, Medical Exams y Care Activities), Planning (Reminders y Notifications) y Asset Management (Clinical Assets, Exam Evidences y Emergency Reports), y en la Web Application los formularios de esos módulos, la activación de sus feature flags y las fotos de perfil. Fusionó los releases de `develop` hacia `main` que desplegaron ambos productos en Render. | `vitalita-backend`: 6; `vitalita-frontend`: 19                                             |
| Alicia Navarro | Integró la Web Application con Vitalita API (IAM, Profiles y configuración de entornos), implementó Subscriptions con pagos mediante Culqi, reemplazó Swagger UI por Scalar y actualizó el Landing Page (video About-the-Product y textos legales). En el informe aplicó GitFlow, redactó las conclusiones, las recomendaciones y la bibliografía, numeró las figuras, agregó la tabla de contenido y documentó las evidencias del Sprint 4.                                     | `vitalita-frontend`: 25; `vitalita-backend`: 14; `langing-page`: 10; `Vitalita-Report`: 49 |
| Gabriel Yanac  | Realizó la evaluación heurística del Landing Page y de la Web Application con sus evidencias, registró y analizó las entrevistas de validación y actualizó su Student Outcome.                                                                                                                                                                                                                                                                                                   | `Vitalita-Report`: 6                                                                       |
| Jorge Videla   | Incorporó las evidencias de colaboración de TB2 y el video About-the-Team.                                                                                                                                                                                                                                                                                                                                                                                                       | `Vitalita-Report`: 2                                                                       |
| Paul Espinoza  | Actualizó el Sprint Backlog del Sprint 3, agregó los tableros de Trello de los Sprints 3 y 4 y coordinó los testimonios del video About-the-Product.                                                                                                                                                                                                                                                                                                                             | `Vitalita-Report`: 4                                                                       |

Como evidencia de la colaboración durante la entrega se revisaron los gráficos de **Contributors** y los **Pull Requests cerrados** de los cuatro repositorios del producto. Estas capturas permiten contrastar la participación registrada en Git con la integración de cambios mediante revisión de ramas.

| Repositorio           | Contributors — TB2                                                                            | Pull Requests cerrados — TB2                                                                             |
| --------------------- | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| **Vitalita-Report**   | ![Contributors TB2 del informe](assets/images/others/contributors-tb2.png)                    | ![Pull Requests cerrados TB2 del informe](assets/images/others/pull-requests-tb2.png)                    |
| **vitalita-frontend** | ![Contributors TB2 del frontend](assets/images/others/contributors-vitalita-frontend-tb2.png) | ![Pull Requests cerrados TB2 del frontend](assets/images/others/pull-requests-vitalita-frontend-tb2.png) |
| **vitalita-backend**  | ![Contributors TB2 del backend](assets/images/others/contributors-vitalita-backend-tb2.png)   | ![Pull Requests cerrados TB2 del backend](assets/images/others/pull-requests-vitalita-backend-tb2.png)   |
| **langing-page**      | ![Contributors TB2 del Landing Page](assets/images/others/contributors-langing-page-tb2.png)  | ![Pull Requests cerrados TB2 del Landing Page](assets/images/others/pull-requests-langing-page-tb2.png)  |

# Tabla de contenido

- [Registro de Versiones del Informe](#registro-de-versiones-del-informe)
- [Project Report Collaboration Insights](#project-report-collaboration-insights)
  - [AV1](#av1)
  - [TB1](#tb1)
  - [AV2](#av2)
  - [TB2](#tb2)
- [Student Outcome](#student-outcome)
- [Capítulo I: Introducción](#capítulo-i-introducción)
  - [1.1. Startup Profile](#11-startup-profile)
    - [1.1.1. Descripción de la startup.](#111-descripción-de-la-startup)
    - [1.1.2. Perfiles de integrantes del equipo](#112-perfiles-de-integrantes-del-equipo)
  - [1.2. Solution Profile](#12-solution-profile)
    - [1.2.1. Antecedentes y problemática](#121-antecedentes-y-problemática)
  - [1.2.2. Lean UX Process](#122-lean-ux-process)
    - [1.2.2.1. Lean UX Problem Statements](#1221-lean-ux-problem-statements)
    - [1.2.2.2. Lean UX Assumptions](#1222-lean-ux-assumptions)
    - [1.2.2.3. Lean UX Hypothesis Statements](#1223-lean-ux-hypothesis-statements)
    - [1.2.2.4. Lean UX Canvas](#1224-lean-ux-canvas)
  - [1.3. Segmentos objetivo](#13-segmentos-objetivo)
    - [Primer segmento objetivo: Enfermeras o cuidadores de adulto mayor](#primer-segmento-objetivo-enfermeras-o-cuidadores-de-adulto-mayor)
    - [Segundo segmento objetivo: Familiares del adulto mayor](#segundo-segmento-objetivo-familiares-del-adulto-mayor)
- [Capítulo II: Requirements Elicitation & Analysis](#capítulo-ii-requirements-elicitation--analysis)
  - [2.1. Competidores](#21-competidores)
    - [2.1.1. Análisis competitivo](#211-análisis-competitivo)
    - [2.1.2. Estrategias y tácticas frente a competidores.](#212-estrategias-y-tácticas-frente-a-competidores)
  - [2.2. Entrevistas](#22-entrevistas)
    - [2.2.1. Diseño de entrevistas](#221-diseño-de-entrevistas)
    - [Segmento 1°: Enfermeras y Cuidadoras de adultos mayores](#segmento-1-enfermeras-y-cuidadoras-de-adultos-mayores)
      - [Perfil y background](#perfil-y-background)
      - [Rutina y tareas](#rutina-y-tareas)
      - [Registro de información](#registro-de-información)
      - [Comunicación con la familia](#comunicación-con-la-familia)
      - [Emergencias](#emergencias)
      - [Tecnología y canales](#tecnología-y-canales)
      - [Objetivos, frustraciones y pago](#objetivos-frustraciones-y-pago)
      - [Cierre](#cierre)
    - [Segmento 2°: Familiares del adulto mayor](#segmento-2-familiares-del-adulto-mayor)
      - [Necesidades durante el día](#necesidades-durante-el-día)
      - [Seguimiento](#seguimiento)
      - [Citas y exámenes](#citas-y-exámenes)
      - [Información por parte de la enfermera](#información-por-parte-de-la-enfermera)
      - [Disponibilidad de información](#disponibilidad-de-información)
      - [Cierre e invitación](#cierre-e-invitación)
      - [2.2.2. Registro de entrevistas](#222-registro-de-entrevistas)
    - [Primer Segmento Objetivo: Enfermeras o Cuidadores de adulto mayor](#primer-segmento-objetivo-enfermeras-o-cuidadores-de-adulto-mayor-1)
      - [Entrevista 1](#entrevista-1)
      - [Entrevista 2](#entrevista-2)
      - [Entrevista 3](#entrevista-3)
    - [Segundo Segmento Objetivo: Familiares del adulto mayor](#segundo-segmento-objetivo-familiares-del-adulto-mayor-1)
      - [Entrevista 1](#entrevista-1-1)
      - [Entrevista 2](#entrevista-2-1)
      - [Entrevista 3](#entrevista-3-1)
      - [2.2.3. Análisis de entrevistas](#223-análisis-de-entrevistas)
  - [2.3. Needfinding](#23-needfinding)
    - [2.3.1. User Personas](#231-user-personas)
    - [2.3.2. User Task Matrix](#232-user-task-matrix)
    - [2.3.3. User Journey Mapping.](#233-user-journey-mapping)
    - [2.3.4. Empathy Mapping.](#234-empathy-mapping)
    - [Primer segmento objetivo:](#primer-segmento-objetivo)
    - [Segundo segmento objetivo:](#segundo-segmento-objetivo)
  - [2.4. Big Picture EventStorming.](#24-big-picture-eventstorming)
  - [2.5. Ubiquitous Language.](#25-ubiquitous-language)
- [Capítulo III: Requirements Specification](#capítulo-iii-requirements-specification)
  - [3.1. User Stories](#31-user-stories)
    - [Epics](#epics)
    - [User Stories](#user-stories)
    - [Technical Stories](#technical-stories)
  - [3.2. Impact Mapping](#32-impact-mapping)
  - [3.3. Product Backlog](#33-product-backlog)
- [Capítulo IV: Product Design](#capítulo-iv-product-design)
  - [4.1. Style Guidelines.](#41-style-guidelines)
    - [4.1.1. General Style Guidelines.](#411-general-style-guidelines)
    - [4.1.2. Web Style Guidelines.](#412-web-style-guidelines)
  - [4.2. Information Architecture.](#42-information-architecture)
    - [4.2.1. Organization Systems.](#421-organization-systems)
    - [4.2.2. Labeling Systems.](#422-labeling-systems)
    - [4.2.3. SEO Tags and Meta Tags.](#423-seo-tags-and-meta-tags)
    - [4.2.4. Searching Systems.](#424-searching-systems)
    - [4.2.5. Navigation Systems.](#425-navigation-systems)
  - [4.3 Landing Page UI Design](#43-landing-page-ui-design)
    - [4.3.1 Landing Page Wireframe](#431-landing-page-wireframe)
    - [4.3.2 Landing Page Mock-up](#432-landing-page-mock-up)
  - [4.4. Web Applications UX/UI Design.](#44-web-applications-uxui-design)
    - [4.4.1. Web Applications Wireframes.](#441-web-applications-wireframes)
    - [4.4.2. Web Applications Wireflow Diagrams.](#442-web-applications-wireflow-diagrams)
    - [4.4.3. Web Applications Mock-ups.](#443-web-applications-mock-ups)
    - [4.4.4. Web Applications User Flow Diagrams.](#444-web-applications-user-flow-diagrams)
  - [4.5. Web Applications Prototyping.](#45-web-applications-prototyping)
  - [4.6. Domain-Driven Software Architecture](#46-domain-driven-software-architecture)
    - [4.6.1. Design-Level EventStorming](#461-design-level-eventstorming)
    - [4.6.2. Software Architecture Context Diagram](#462-software-architecture-context-diagram)
    - [4.6.3. Software Architecture Container Diagrams](#463-software-architecture-container-diagrams)
    - [4.6.4. Software Architecture Components Diagrams](#464-software-architecture-components-diagrams)
  - [4.7. Software Object-Oriented Design](#47-software-object-oriented-design)
    - [4.7.1. Class Diagrams](#471-class-diagrams)
  - [4.8. Database Design](#48-database-design)
    - [4.8.1. Database Diagrams](#481-database-diagrams)
- [Capítulo V: Product Implementation, Validation & Deployment](#capítulo-v-product-implementation-validation--deployment)
  - [5.1. Software Configuration Management](#51-software-configuration-management)
    - [5.1.1. Software Development Environment Configuration](#511-software-development-environment-configuration)
    - [5.1.2. Source Code Management](#512-source-code-management)
    - [5.1.3. Source Code Style Guide & Conventions](#513-source-code-style-guide--conventions)
    - [5.1.4. Software Deployment Configuration](#514-software-deployment-configuration)
  - [5.2. Landing Page, Services & Applications Implementation](#52-landing-page-services--applications-implementation)
    - [5.2.1. Sprint 1](#521-sprint-1)
    - [5.2.2. Sprint 2](#522-sprint-2)
    - [5.2.3. Sprint 3](#523-sprint-3)
    - [5.2.4. Sprint 4](#524-sprint-4)
  - [5.3. Validation Interviews](#53-validation-interviews)
    - [5.3.1. Diseño de Entrevistas](#531-diseño-de-entrevistas)
    - [5.3.2. Registro de Entrevistas](#532-registro-de-entrevistas)
    - [Entrevista N.º1](#entrevista-nº1)
    - [Entrevista N.º2](#entrevista-nº2)
    - [Entrevista N.º3](#entrevista-nº3)
    - [Entrevista N.º4](#entrevista-nº4)
    - [Entrevista N.º5](#entrevista-nº5)
    - [Entrevista N.º6](#entrevista-nº6)
    - [5.3.3. Evaluaciones según heurísticas](#533-evaluaciones-según-heurísticas)
  - [5.4. Video About-the-Product](#54-video-about-the-product)
- [Conclusiones](#conclusiones)
  - [Conclusiones y recomendaciones](#conclusiones-y-recomendaciones)
    - [Conclusiones](#conclusiones-1)
    - [Recomendaciones](#recomendaciones)
  - [Video About-the-Team](#video-about-the-team)
- [Bibliografía](#bibliografía)
  - [Contexto del problema y marco normativo](#contexto-del-problema-y-marco-normativo)
  - [Experiencia de usuario y validación](#experiencia-de-usuario-y-validación)
  - [Arquitectura de software](#arquitectura-de-software)
  - [Desarrollo del Landing Page y la Web Application](#desarrollo-del-landing-page-y-la-web-application)
  - [Desarrollo del RESTful API](#desarrollo-del-restful-api)
  - [Gestión del proyecto, código fuente y despliegue](#gestión-del-proyecto-código-fuente-y-despliegue)
- [Anexos](#anexos)

# Student Outcome

El curso contribuye al cumplimiento del **Student Outcome ABET – EAC - Student Outcome 5**.

**Criterio:** La capacidad de funcionar efectivamente en un equipo cuyos miembros juntos proporcionan liderazgo, crean un entorno de colaboración e inclusivo, establecen objetivos, planifican tareas y cumplen objetivos.

En el siguiente cuadro se describen las acciones realizadas y las conclusiones alcanzadas por el grupo, las cuales permiten sustentar el cumplimiento del ABET – EAC - Student Outcome 5.

| Criterio específico                                                                                | Acciones realizadas                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Conclusiones                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Trabaja en equipo para proporcionar liderazgo en forma conjunta**                                | **Espinoza Lopez, Paul Alexandro Angel**<br>**AV1:** Preparó y condujo la reunión de Sprint Planning 1, en la que el equipo acordó el Sprint Goal y la velocidad del Sprint. Lideró las secciones de beneficios y segmentos del Landing Page y condujo entrevistas a ambos segmentos objetivo, compartiendo los resultados con el equipo para apoyar la construcción de los artefactos de análisis de usuarios.<br>**TB1:** Lideró el área **Monitoring & Clinical Records** durante el Sprint 2, coordinando la definición y validación de reportes diarios, signos vitales, medicación, citas, exámenes y actividades de cuidado. Participó además en revisiones cruzadas para validar la integración con los demás módulos.<br>**AV2:** Colaboró en las actividades de desarrollo del backend, aportando ideas y apoyando en la elaboración de Technical Stories y la definición de los Bounded Contexts.<br>**TB2:** Apoyó al equipo en la revisión de los avances del backend y en la integración de los módulos, compartiendo conocimientos y colaborando en la solución de dificultades técnicas.<br><br>**Navarro Chang, Alicia Avril**<br>**AV1:** Lideró la estructura base, navegación e integración del Landing Page, consolidando en una sola versión los aportes desarrollados por los demás integrantes. Condujo la entrevista a una enfermera con más de veinte años de experiencia, cuyo hallazgo sobre el Kardex aportó información relevante para orientar la propuesta del producto.<br>**TB1:** Lideró el área **IAM & Shared Experience**, coordinando el acceso por roles, registro de usuarios, internacionalización, navegación compartida y contenido legal. Supervisó que los elementos compartidos mantuvieran una experiencia coherente entre los diferentes módulos. Condujo además la revisión del Landing Page frente a la retroalimentación recibida, identificando contenido sin completar que había sido publicado en el sitio, y lideró la integración de las correcciones, validando cada publicación sobre el entorno desplegado antes de darla por concluida.<br>**AV2:** Actualizó el Landing Page con los videos About-the-Product y About-the-Team, internacionalización y corrección de caché; elaboró ambos videos y configuró la base de datos en TiDB Cloud para el despliegue de la API.<br>**TB2:** Integró la Web Application con Vitalita API (autenticación JWT con renovación, perfiles, adultos mayores, acceso familiar y monitoreo); implementó el bounded context Subscriptions con cobro real mediante Culqi; reemplazó Swagger UI por Scalar; adoptó GitFlow en el repositorio del informe y completó conclusiones, recomendaciones, Software Configuration Management y el Sprint 4.<br><br>**Roque Tello, Jack Eddie**<br>**AV1:** Lideró la sección About & Team del Landing Page. Propuso el modelado de bounded contexts y los diagramas C4, coordinándolos con los diagramas de clases para mantener consistencia entre el modelo de dominio y la arquitectura. También condujo una entrevista correspondiente al segundo segmento objetivo.<br>**TB1:** Lideró el área **Planning, Subscriptions & Integration**, coordinando calendario, recordatorios, notificaciones, suscripciones e integración transversal de la aplicación. Asumió además la mayor parte de la implementación de la Web Application, desarrollando los bounded contexts de autenticación, perfiles, monitoreo, recursos, dashboard, planificación y suscripciones, y condujo la integración entre ellos mediante revisiones cruzadas con los líderes de cada área. Lideró también el despliegue de la solución, publicando la Web Application y la API provisional en el entorno de operación. Participó en la reorganización del Product Backlog y en la separación de Technical Stories.<!-- Pendiente: AV2 y TB2 de Jack Roque --><br><br>**Videla Ventura, Jorge Joseph**<br>**AV1:** Participó en la elaboración e integración del Big Picture EventStorming, Ubiquitous Language y artefactos correspondientes al segundo segmento objetivo.<br>**TB1:** Lideró el área **Profiles & Family Access**, coordinando la definición de perfiles de adultos mayores y cuidadoras, invitaciones y control de acceso de familiares autorizados. Participó además en la revisión y división de User Stories de mayor tamaño.<br>**AV2:** Participó junto al equipo en la definición de los requerimientos técnicos, contribuyendo a la elaboración de Technical Stories y al diseño de los Bounded Contexts relacionados con el backend.<br>**TB2:** Colaboró en la revisión de los módulos del backend, contribuyendo a la identificación de mejoras y a la documentación de los avances técnicos.<br><br>**Yanac Flores, Gabriel Stefano**<br>**AV1:** Lideró la sección de planes y precios del Landing Page, incluyendo los métodos de pago y el carrusel de planes. Desarrolló y coordinó artefactos como User Stories, Impact Mapping, Product Backlog, Class Diagrams y Database Diagrams, manteniendo coherencia con la arquitectura definida por el equipo.<br>**TB1:** Lideró el área **Assets, Dashboard & Emergency**, coordinando evidencias clínicas, dashboard familiar, historial consolidado y resumen de emergencia. Elaboró además los diagramas generales simplificados de clases y base de datos e incorporó las correcciones relacionadas con los proveedores externos de la arquitectura.<br>**AV2:** Contribuyó al trabajo colaborativo mediante el análisis de requerimientos y la elaboración de Technical Stories, participando también en la definición de los Bounded Contexts del backend. Asimismo, colaboró en la preparación del proceso de validación de Vitalita mediante el diseño de entrevistas dirigidas a los dos segmentos objetivo, definiendo preguntas y actividades orientadas a evaluar la experiencia de usuario. También contribuyó a la documentación de los servicios del backend.<br>**TB2:** Brindó apoyo en las actividades de desarrollo del backend junto con los demás integrantes, colaborando en la revisión de funcionalidades y en la actualización de la documentación técnica. Asumió la revisión y actualización de los artefactos de investigación de usuarios, completando el registro de entrevistas y corrigiendo el análisis del segundo segmento objetivo. Además, realizó la evaluación heurística del Landing Page y la Web Application, identificando problemas de usabilidad y formulando recomendaciones de mejora sustentadas mediante evidencias.                                                                                                                                                                                                                                                                                                                                                                                                            | **AV1:** El liderazgo fue distribuido entre las diferentes áreas del Landing Page y los artefactos del informe, permitiendo que los integrantes asumieran responsabilidades principales de acuerdo con las necesidades del producto y colaboraran de manera cruzada en las demás actividades.<br><br>La integración de los aportes de desarrollo, análisis de usuarios y arquitectura en un único incremento evidenció la capacidad del equipo para combinar responsabilidades individuales en un resultado común.<br><br>**TB1:** Durante el Sprint 2 se estableció un líder para cada una de las cinco áreas funcionales principales, mientras que los demás integrantes participaron como colaboradores y revisores cruzados.<br><br>Esta distribución permitió integrar en una misma aplicación los módulos de autenticación, perfiles, seguimiento clínico, recursos, dashboard, planificación y suscripciones, manteniendo responsabilidades claras y un objetivo común.<br><br>**AV2:** Durante el Sprint 3, el equipo orientó sus esfuerzos hacia la implementación de los servicios del backend, la actualización del Landing Page y la preparación de las actividades de validación del producto. La colaboración en la definición de requerimientos técnicos, Technical Stories y Bounded Contexts permitió mantener la coherencia entre el modelo de dominio, la arquitectura y los servicios implementados.<br><br>La distribución de responsabilidades entre los integrantes contribuyó a la construcción de una base tecnológica común para la posterior integración de la Web Application con Vitalita API.<br><br>**TB2:** Durante el Sprint 4, el equipo consolidó los incrementos desarrollados en las etapas anteriores, coordinando la integración del frontend con el backend, la implementación de las funcionalidades restantes, la documentación técnica y la validación de la experiencia de usuario.<br><br>El liderazgo compartido permitió combinar las contribuciones individuales en una solución integrada y desplegada. Asimismo, la revisión de los artefactos de investigación y la evaluación heurística facilitaron la identificación de oportunidades de mejora, fortaleciendo la calidad del producto y del informe final.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| **Crea un entorno colaborativo e inclusivo, establece metas, planifica tareas y cumple objetivos** | **Espinoza Lopez, Paul Alexandro Angel**<br>**AV1:** Mantuvo el Registro de Versiones del informe, permitiendo al equipo contrastar los avances realizados con la planificación acordada. Participó en la organización del Sprint Planning 1 y en la definición del Sprint Goal, Story Points y tareas necesarias para completar el Landing Page.<br>**TB1:** Participó en la planificación y validación del Sprint 2 y colaboró con las demás áreas funcionales además de su responsabilidad principal en Monitoring & Clinical Records. Validó que los registros clínicos pudieran integrarse con perfiles, dashboard y planificación del cuidado.<br>**AV2:** Participó en la planificación de actividades técnicas y en la organización de la documentación del proyecto, coordinando con sus compañeros para cumplir los objetivos establecidos.<br>**TB2:** Colaboró en la organización de evidencias y documentación técnica, dando seguimiento a las tareas asignadas para contribuir al cumplimiento de los entregables.<br><br>**Navarro Chang, Alicia Avril**<br>**AV1:** Preparó la estructura compartida del Landing Page, incluyendo navegación, estilos base, comportamiento responsive y elementos interactivos, proporcionando una base común sobre la cual los demás integrantes incorporaron sus respectivas secciones. También colaboró en la integración final antes del despliegue.<br>**TB1:** Incorporó correcciones derivadas de la retroalimentación de AV1, incluyendo ajustes en la carátula, potencial demográfico de los segmentos y precios del benchmark. También colaboró con las demás áreas para mantener consistencia en navegación, acceso por roles, internacionalización y elementos compartidos. En el Landing Page integró los call-to-action con la Web Application desplegada, de modo que cada segmento objetivo accede a la vista que le corresponde; completó la cobertura de internacionalización y estableció el inglés como idioma por defecto; corrigió la navegación del footer y los accesos a contacto, redes sociales y documentos legales; alineó los planes publicados con los definidos en la aplicación; completó el contenido de la sección de preguntas frecuentes; e incorporó una galería con capturas reales del producto. Documentó además en el informe la evidencia de Sprint Backlog, desarrollo, ejecución y despliegue correspondiente al Landing Page.<br>**AV2:** Actualizó el Landing Page con los videos About-the-Product y About-the-Team, internacionalización y corrección de caché; elaboró ambos videos y configuró la base de datos en TiDB Cloud para el despliegue de la API.<br>**TB2:** Integró la Web Application con Vitalita API (autenticación JWT con renovación, perfiles, adultos mayores, acceso familiar y monitoreo); implementó el bounded context Subscriptions con cobro real mediante Culqi; reemplazó Swagger UI por Scalar; adoptó GitFlow en el repositorio del informe y completó conclusiones, recomendaciones, Software Configuration Management y el Sprint 4.<br><br>**Roque Tello, Jack Eddie**<br>**AV1:** Participó en la documentación del Sprint Planning, la matriz de Aspect Leaders and Collaborators y el Sprint Backlog, contribuyendo a hacer explícita la distribución de responsabilidades y el seguimiento de las tareas. Coordinó además sus artefactos de arquitectura con los modelos elaborados por otros integrantes.<br>**TB1:** Organizó la documentación correspondiente al Sprint 2 y participó en la separación de Technical Stories y en la incorporación de nuevas User Stories. Implementó la mayor parte de las User Stories comprometidas en el Sprint, integrando los aportes definidos por cada líder de área en una aplicación funcional. Configuró el despliegue de la Web Application y de la API provisional en Render, incluyendo las variables de entorno que permiten que la aplicación opere en producción sin depender de la ejecución local, con lo que el equipo dejó de requerir un entorno propio para demostrar la solución. Coordinó además la integración transversal entre planificación, notificaciones y suscripciones.<!-- Pendiente: AV2 y TB2 de Jack Roque --><br><br>**Videla Ventura, Jorge Joseph**<br>**AV1:** Integró artefactos de EventStorming, Ubiquitous Language y análisis del segundo segmento en el repositorio colaborativo. También realizó ajustes en imágenes y rutas de los artefactos.<br>**TB1:** Participó en la revisión y división de historias estimadas inicialmente con un tamaño elevado, contribuyendo a mantener tareas más manejables y trazables. También colaboró en la consolidación de conclusiones, bibliografía, anexos y evidencias del Sprint 2.<br>**AV2:** Coordinó con sus compañeros la distribución y organización de actividades relacionadas con la documentación técnica, contribuyendo al cumplimiento de los objetivos del proyecto.<br>**TB2:** Participó en la planificación y seguimiento de las tareas asignadas, organizando las evidencias y actualizando la documentación para mantener los entregables ordenados.<br><br>**Yanac Flores, Gabriel Stefano**<br>**AV1:** Mantuvo la trazabilidad entre User Stories, Impact Mapping y Product Backlog, y coordinó los diagramas de clases y base de datos con la arquitectura definida en los bounded contexts. Sus aportes fueron integrados progresivamente al repositorio compartido mediante commits independientes.<br>**TB1:** Incorporó las correcciones solicitadas mediante la elaboración de vistas generales simplificadas de clases y base de datos, manteniendo los diagramas detallados por bounded context. También colaboró en la actualización de proveedores externos y en la integración del área Assets, Dashboard & Emergency.<br>**AV2:** Apoyó en la organización de las tareas del equipo y en la elaboración de documentación técnica, coordinando actividades para alcanzar los objetivos establecidos. Colaboró en las actividades de validación del producto mediante la elaboración de preguntas y tareas para las entrevistas de cuidadores y familiares, contribuyendo a establecer criterios comunes para evaluar la experiencia de usuario. Asimismo, apoyó la documentación del incremento de software correspondiente al Sprint 3.<br>**TB2:** Contribuyó a organizar los avances y evidencias del proyecto, dando seguimiento a las actividades pendientes y apoyando en el cumplimiento de los entregables del Sprint 4. Participó en la revisión de las transcripciones de las entrevistas, la corrección de resultados de investigación y la evaluación de las diez heurísticas de Nielsen. Documentó diez hallazgos de usabilidad con sus niveles de severidad, evidencias y recomendaciones de mejora. Asimismo, elaboró e incorporó el video de evidencia de ejecución del Sprint 4, demostrando el recorrido desde el Landing Page hasta la Web Application. | **AV1:** El equipo definió un Sprint Goal común, organizó las actividades mediante una matriz de responsables y un Sprint Backlog registrado en Trello, y completó las cuatro User Stories comprometidas, correspondientes a **10 de 10 Story Points**.<br><br>El uso de reuniones virtuales, repositorios compartidos y revisión cruzada permitió que los integrantes trabajaran sobre responsabilidades distintas manteniendo comunicación y trazabilidad sobre un mismo incremento del producto.<br><br>**TB1:** El Sprint 2 tuvo como objetivo implementar la primera versión integrada de la Web Application para cuidadoras y familiares. El equipo comprometió **32 User Stories equivalentes a 113 Story Points y completó los 113 Story Points planificados**.<br><br>La separación del trabajo por áreas funcionales y bounded contexts, acompañada de revisiones cruzadas, permitió integrar los aportes de los cinco integrantes y validar localmente los principales flujos de la aplicación utilizando el frontend junto con JSON Server.<br><br>Como oportunidad de mejora, se identificó la necesidad de registrar desde el inicio del Sprint las horas de trabajo y la trazabilidad individual para facilitar el seguimiento de futuras iteraciones.<br><br>**AV2:** Durante el Sprint 3, el equipo organizó las actividades relacionadas con el desarrollo del backend, la documentación de los servicios, la actualización del Landing Page y la preparación de las entrevistas de validación. La planificación de las tareas y la coordinación entre los integrantes permitieron avanzar en la implementación de los servicios necesarios para reemplazar progresivamente la API provisional.<br><br>El uso de repositorios compartidos, herramientas de gestión de tareas y documentación técnica contribuyó a mantener la comunicación y la trazabilidad de los avances, facilitando la incorporación de los distintos aportes al proyecto.<br><br>**TB2:** Durante el Sprint 4, el equipo estableció como objetivo consolidar la versión final de Vitalita, integrando la Web Application con los servicios del backend y completando las funcionalidades comprometidas. El Sprint Backlog registró **15 work items con una estimación total de 62 horas**, todos documentados con estado Done.<br><br>La distribución de responsabilidades, el seguimiento mediante Trello y el uso de ramas y Pull Requests bajo el flujo GitFlow permitieron organizar las contribuciones individuales y consolidar los entregables del proyecto.<br><br>Asimismo, la documentación de las evidencias de desarrollo, ejecución, despliegue y evaluación heurística permitió sustentar los resultados alcanzados y las oportunidades de mejora identificadas. De esta manera, el equipo evidenció su capacidad para establecer objetivos comunes, coordinar actividades y colaborar en la construcción de una solución integrada. |

# Capítulo I: Introducción

## 1.1. Startup Profile

### 1.1.1. Descripción de la startup.

**Mobvite** es una startup tecnológica enfocada en optimizar el control y la gestión del cuidado diario de adultos mayores en el Perú mediante una propuesta SaaS accesible, confiable y escalable. Su producto principal es Vitalita, una plataforma de seguimiento que centraliza el historial clínico, las citas médicas, los exámenes y el monitoreo diario de pacientes, facilitando la colaboración transparente entre cuidadoras independientes y familiares.

La solución integra el registro estructurado de la evolución del paciente, un sistema de alertas para recordatorios y un generador instantáneo de informes en formato PDF ante emergencias clínicas. Esto permite a enfermeras, cuidadoras y familiares mantenerse informados en tiempo real, eliminando la dispersión de información en cuadernos físicos o chats de WhatsApp. A diferencia de esquemas manuales o aplicaciones genéricas internacionales, Vitalita se posiciona como una herramienta especializada en el flujo cuidadora–familiar–clínica adaptada al contexto local, con un modelo de suscripción flexible y soporte para los principales medios de pago del país.

![Vitalita Logo](assets/images/others/vitalita-logo.png)

**Misión:** Brindar a las cuidadoras y familiares una plataforma confiable, accesible y centralizada para gestionar el cuidado diario de adultos mayores, garantizando un seguimiento transparente, la prevención de olvidos médicos y la disponibilidad inmediata de historiales clínicos ante cualquier emergencia.

**Visión:** Consolidarnos como la solución de referencia en el seguimiento digital del cuidado de adultos mayores en el país, impulsando una atención más profesional, segura y conectada entre los profesionales de la salud, las familias y el ecosistema clínico.

### 1.1.2. Perfiles de integrantes del equipo

| Foto                                                          | Nombre                                            | Descripción                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ![Paul Photo](assets/images/team-photos/paul-photo.png)       | Espinoza Lopez, Paul Alexandro Angel (U20241E321) | Estudiante de Ingeniería de Software con conocimientos en C++, SQL y Python. Me considero una persona responsable que no duda para tomar decisiones fuertes en el momento que se presentan, suelo ser muy autocrítico y siempre estoy para ayudar y escuchar a mis demás compañeros.                                                                                              |
| ![Alicia Photo](assets/images/team-photos/alicia-photo.png)   | Navarro Chang, Alicia Avril (U20231D637)          | Estudiante de Ingeniería de Software dedicada y analítica, con facilidad para el trabajo en equipo y un fuerte compromiso en cada proyecto. Tengo conocimientos en JavaScript, C++, html y css.                                                                                                                                                                                   |
| ![Jack Photo](assets/images/team-photos/jack-photo.png)       | Roque Tello, Jack Eddie (U20221C448)              | Estudiante de Ingenieria de Software con conocimientos en C++, C#, Java y JavaScript. Me considero una persona competitiva y con muchas ganas de aprender. Estoy dispuesto a trabajar de la mejor manera con mi equipo para lograr un mejor proyecto.                                                                                                                             |
| ![Jorge Photo](assets/images/team-photos/jorge-photo.png)     | Videla Ventura, Jorge Joseph (U202220648)         | Estudiante de ingeniería de Software. He practicado con Python, C++, Java entre otros. Me considero alguien responsable, colaborativo, amable y dispuesto a ayudar a mis compañeros, soy alguien que se esfuerza por encontrar soluciones a problemas.                                                                                                                            |
| ![Gabriel Photo](assets/images/team-photos/gabriel-photo.png) | Yanac Flores, Gabriel Stefano (U20241D945)        | Soy un estudiante de Ingeniería de Software apasionado por la programación, especialmente en el ámbito del modding de videojuegos. Paso la mayor parte de mi tiempo desarrollando y experimentando con nuevas ideas, lo que me ha permitido fortalecer mis habilidades técnicas y creativas. Me considero una persona dedicada, curiosa y con muchas ganas de seguir aprendiendo. |

## 1.2. Solution Profile

### 1.2.1. Antecedentes y problemática

El Perú atraviesa un proceso de envejecimiento acelerado: según los primeros resultados de los Censos Nacionales 2025, el 14,8 % de la población tiene 60 años o más, frente al 11,7 % registrado en 2017. A medida que crece esta población, crece también la cantidad de adultos mayores que requieren cuidado continuo en sus hogares, a cargo de enfermeras y cuidadoras contratadas por sus familias. Sin embargo, la información que se genera durante ese cuidado sigue registrándose en cuadernos, fotografías y conversaciones de WhatsApp.

| Pregunta                | Respuesta                                                                                                                                                                                                                      |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **What** (¿Qué?)        | La información del cuidado del adulto mayor (citas, exámenes, medicación, signos vitales y evolución diaria) se registra de forma dispersa y no está disponible cuando se necesita.                                            |
| **Who** (¿Quién?)       | Enfermeras y cuidadoras que generan la información, y familiares que necesitan consultarla.                                                                                                                                    |
| **Where** (¿Dónde?)     | En los hogares de adultos mayores bajo cuidado domiciliario en el Perú, con foco inicial en Lima Metropolitana.                                                                                                                |
| **When** (¿Cuándo?)     | Durante la jornada diaria de cuidado, después de cada cita médica y, de forma crítica, ante una emergencia clínica.                                                                                                            |
| **Why** (¿Por qué?)     | No existe una herramienta que centralice el seguimiento y lo comparta entre cuidadora y familia. Las alternativas disponibles resuelven teleasistencia o localización, no el registro clínico consultable.                     |
| **How** (¿Cómo?)        | Hoy mediante el Kardex en papel, cuadernos, pizarras, alarmas del celular y grupos de WhatsApp. En las entrevistas, una familiar relató haber perdido cerca de dos días buscando un resultado de laboratorio enviado por chat. |
| **How much** (¿Cuánto?) | El costo es de tiempo y de riesgo: horas dedicadas a reportar manualmente a la familia, olvidos de citas o dosis, y demoras en una emergencia por no contar con el historial del paciente.                                     |

**Objetivos de la solución**

1. Centralizar el registro del cuidado diario, las citas y los exámenes del adulto mayor.
2. Dar a los familiares acceso de consulta al seguimiento sin depender de la cuidadora.
3. Poner a disposición un resumen de emergencia con la información clínica relevante del paciente.

**Restricciones del alcance**

- La solución registra y organiza información; no emite diagnósticos ni recomendaciones médicas.
- El familiar accede en modalidad de solo lectura.
- El producto se entrega como aplicación web responsive; no incluye aplicación móvil nativa.

## 1.2.2. Lean UX Process

El Lean UX Process permite formular y validar las principales suposiciones relacionadas con el modelo de negocio, los usuarios, los beneficios esperados y las características propuestas para Vitalita. A partir de estas suposiciones se establecen hipótesis medibles que permitirán contrastar progresivamente si la solución genera valor para los segmentos objetivo.

### 1.2.2.1. Lean UX Problem Statements

**El estado actual** del cuidado diario de adultos mayores en el Perú **se ha enfocado principalmente en** personas cuidadoras y profesionales de enfermería que registran información sobre citas médicas, exámenes, signos vitales, medicamentos y evolución diaria mediante medios dispersos como cuadernos físicos, fotografías, agendas, alarmas del teléfono o conversaciones de WhatsApp. Al mismo tiempo, los familiares dependen frecuentemente de mensajes, llamadas o reportes realizados por la persona cuidadora para conocer el estado reciente del adulto mayor.

**Lo que los productos y servicios existentes no logran resolver** completamente es la centralización del seguimiento cotidiano de un adulto mayor en un espacio digital compartido que permita a la persona cuidadora registrar información de manera estructurada y a los familiares autorizados consultarla oportunamente, reduciendo la dependencia de registros físicos, conversaciones dispersas y archivos difíciles de localizar.

**Nuestro servicio abordará esta brecha** al permitir registrar y organizar el seguimiento diario, las citas médicas, los exámenes y sus evidencias; configurar recordatorios sobre actividades relevantes; compartir información actualizada con familiares autorizados; y generar un reporte consolidado y exportable con información relevante del cuidado del adulto mayor cuando sea necesario.

**Nuestro enfoque inicial será** las personas cuidadoras y profesionales de enfermería independientes que atienden adultos mayores en el Perú, junto con los familiares directamente involucrados en su seguimiento y cuidado.

**Sabremos que tenemos éxito cuando veamos** personas cuidadoras utilizando Vitalita de manera recurrente para registrar información del adulto mayor en lugar de depender exclusivamente de medios dispersos; familiares consultando directamente la plataforma para mantenerse informados; y ambos segmentos utilizando los registros consolidados de Vitalita para encontrar y compartir información relevante del adulto mayor cuando la necesiten.

### 1.2.2.2. Lean UX Assumptions

#### a) Business Assumptions

1. Creemos que existe una necesidad de centralizar digitalmente la información generada durante el cuidado cotidiano de adultos mayores entre personas cuidadoras, profesionales de enfermería y familiares en el Perú.
2. Creemos que un modelo freemium acompañado de planes de suscripción mensual o anual puede ser viable si las funcionalidades de pago proporcionan suficiente valor adicional, como la gestión de múltiples adultos mayores, mayor almacenamiento o funcionalidades avanzadas.
3. Creemos que ofrecer medios de pago familiares para los usuarios peruanos puede disminuir la fricción durante la contratación de los planes de pago y favorecer la conversión a una suscripción.
4. Creemos que Vitalita puede diferenciarse de otras alternativas mediante su especialización en la organización del seguimiento diario y el intercambio de información entre cuidador y familiar dentro del contexto peruano.
5. Creemos que Vitalita puede diferenciarse de las plataformas de intermediación de cuidadores porque su propuesta no consiste principalmente en conectar familias con nuevos cuidadores, sino en proporcionar herramientas de gestión para relaciones de cuidado que ya existen.
6. Creemos que las agencias de cuidadores, organizaciones especializadas en atención de adultos mayores y otras instituciones relacionadas con el cuidado pueden convertirse posteriormente en canales de adquisición y adopción de la plataforma.

#### b) Business Outcome Assumptions

1. Incrementar progresivamente el número de personas cuidadoras activas que utilizan Vitalita de manera recurrente.
2. Incrementar la frecuencia con la que los usuarios registran actividades relacionadas con el seguimiento del adulto mayor.
3. Incrementar la retención de personas cuidadoras mediante funcionalidades utilizadas de manera recurrente durante su jornada de cuidado.
4. Incrementar la cantidad y proporción de familiares invitados que activan sus cuentas y consultan el seguimiento del adulto mayor.
5. Incrementar progresivamente la cantidad de adultos mayores gestionados por usuarios con planes de pago.
6. Incrementar la conversión de usuarios del plan gratuito hacia planes de suscripción.
7. Reducir progresivamente la tasa de cancelación de las suscripciones a medida que los usuarios incorporan Vitalita a su rutina de cuidado.

#### c) User Assumptions

1. Creemos que nuestro segmento principal está compuesto por personas cuidadoras y profesionales de enfermería que atienden adultos mayores en el Perú y que poseen conocimientos básicos para utilizar smartphones y aplicaciones digitales.
2. Creemos que nuestro segundo segmento está compuesto por familiares responsables o involucrados en el cuidado de un adulto mayor que necesitan mantenerse informados incluso cuando no pueden acompañarlo durante toda la jornada.
3. Creemos que un mismo adulto mayor puede requerir que más de un familiar autorizado consulte su seguimiento.
4. Creemos que algunas personas cuidadoras pueden gestionar más de un adulto mayor y necesitar alternar entre sus perfiles dentro de la plataforma.

#### d) User Outcome and Benefit Assumptions

1. Creemos que las personas cuidadoras buscan reducir el tiempo dedicado a organizar y comunicar repetidamente la información relacionada con el cuidado del adulto mayor.
2. Creemos que las personas cuidadoras buscan reducir el riesgo de olvidar citas, terapias, exámenes u otras actividades relevantes del cuidado.
3. Creemos que las personas cuidadoras buscan mantener la información del adulto mayor organizada y disponible cuando la necesiten.
4. Creemos que utilizar registros estructurados puede ayudar a las personas cuidadoras a transmitir una imagen de mayor organización y profesionalismo frente a las familias.
5. Creemos que los familiares buscan mantenerse informados sobre el estado reciente del adulto mayor sin depender constantemente de llamadas o mensajes a la persona cuidadora.
6. Creemos que los familiares buscan acceder rápidamente a información relevante y previamente registrada cuando ocurre una situación inesperada o una emergencia.

#### e) Feature Assumptions

1. Creemos que un módulo de citas médicas permitirá registrar y consultar de forma estructurada la fecha, especialidad, resultado y observaciones asociadas a las citas del adulto mayor.
2. Creemos que un módulo de exámenes y evidencias permitirá mantener organizados los resultados de exámenes y asociar evidencias fotográficas para facilitar su posterior consulta.
3. Creemos que un módulo de seguimiento diario permitirá registrar de forma estructurada información relevante como signos vitales, actividades, estado de ánimo y observaciones de la persona cuidadora.
4. Creemos que un sistema de recordatorios permitirá advertir oportunamente sobre próximas citas, terapias y otras actividades pendientes relacionadas con el cuidado.
5. Creemos que un panel compartido para familiares autorizados permitirá consultar información reciente del adulto mayor sin depender continuamente de mensajes o llamadas.
6. Creemos que un generador de reportes en formato PDF permitirá consolidar información relevante previamente registrada y facilitar su consulta o intercambio cuando sea necesario.
7. Creemos que un módulo de suscripción y pagos permitirá gestionar diferentes planes de Vitalita y facilitar la contratación de funcionalidades adicionales.

### 1.2.2.3. Lean UX Hypothesis Statements

#### H1 - Registro de citas médicas

Creemos que lograremos incrementar el uso recurrente de Vitalita si las personas cuidadoras y profesionales de enfermería logran mantener organizadas y disponibles las citas médicas del adulto mayor mediante un módulo que permita registrar fecha, especialidad, resultados y observaciones.

Sabremos que la hipótesis muestra evidencia favorable cuando al menos el 80% de las citas acompañadas por usuarios activos durante el periodo de validación sean registradas en Vitalita dentro de las 24 horas posteriores a su realización.

#### H2 - Registro de exámenes con evidencia

Creemos que lograremos incrementar la frecuencia de uso y la retención de las personas cuidadoras si estas logran mantener los resultados de exámenes organizados y disponibles para futuras consultas mediante un módulo de exámenes que permita registrar resultados y adjuntar evidencias fotográficas.

Sabremos que la hipótesis muestra evidencia favorable cuando al menos el 70% de los exámenes registrados durante el periodo de validación incluyan información del resultado o una evidencia asociada y puedan ser posteriormente localizados por el usuario desde la plataforma.

#### H3 - Seguimiento diario

Creemos que lograremos incrementar la participación recurrente y la retención de personas cuidadoras activas si estas logran registrar y comunicar de forma organizada la evolución diaria del adulto mayor mediante un módulo de seguimiento diario.

Sabremos que la hipótesis muestra evidencia favorable cuando al menos el 60% de las personas cuidadoras activas registren información de seguimiento del adulto mayor durante cinco de cada siete días en el periodo evaluado.

#### H4 - Recordatorios automáticos

Creemos que lograremos incrementar el uso recurrente de Vitalita y contribuir a la retención de las personas cuidadoras si estas logran organizar y recordar oportunamente actividades pendientes relacionadas con el cuidado mediante un sistema de recordatorios de citas, terapias y otras actividades programadas.

Sabremos que la hipótesis muestra evidencia favorable cuando al menos el 75% de los recordatorios con fecha límite sean consultados o marcados como revisados antes del momento programado durante el periodo de validación.

#### H5 - Panel compartido para familiares

Creemos que lograremos incrementar la activación y el uso recurrente de cuentas familiares si los familiares autorizados logran mantenerse informados sobre el seguimiento reciente del adulto mayor sin depender constantemente de mensajes o llamadas mediante un panel compartido de consulta.

Sabremos que la hipótesis muestra evidencia favorable cuando al menos el 60% de los familiares invitados activen su cuenta y consulten el seguimiento del adulto mayor al menos una vez por semana durante el periodo de validación.

#### H6 - Reporte consolidado en PDF

Creemos que lograremos incrementar el valor percibido y el uso recurrente de Vitalita por parte de personas cuidadoras y familiares si estos logran acceder rápidamente a información previamente registrada sobre el cuidado del adulto mayor cuando necesitan consultarla o compartirla mediante un generador de reportes consolidados en formato PDF.

Sabremos que la hipótesis muestra evidencia favorable cuando al menos el 80% de los participantes de las sesiones de validación puedan generar el reporte y localizar en él la información solicitada durante el escenario de prueba sin recurrir a fuentes externas como chats o cuadernos.

#### H7 - Suscripción y métodos de pago

Creemos que lograremos incrementar la conversión de usuarios del plan gratuito hacia planes de pago si las personas cuidadoras que requieren funcionalidades adicionales logran contratar el plan correspondiente mediante un proceso de pago sencillo y compatible con métodos de pago accesibles para ellas utilizando el módulo de suscripciones de Vitalita.

Sabremos que la hipótesis muestra evidencia favorable cuando los usuarios interesados en adquirir un plan puedan completar correctamente el flujo de suscripción durante las pruebas de validación y se observe posteriormente conversión de usuarios activos del plan gratuito hacia algún plan de pago.

### 1.2.2.4. Lean UX Canvas

![Lean UX Canvas](assets/images/figures/Leanux-canvas.png)

## 1.3. Segmentos objetivo

Según los primeros resultados de los Censos Nacionales 2025 del INEI, el Perú cuenta con 34 157 732 habitantes, de los cuales el 14,8 % tiene 60 años o más, lo que equivale aproximadamente a 5,06 millones de adultos mayores. El índice de envejecimiento alcanzó 65 adultos mayores por cada 100 menores de 15 años, el nivel más alto registrado en el país, y el INEI proyecta que hacia 2040 la población adulta mayor superará a la menor de 15 años. Lima Metropolitana concentra 10,1 millones de habitantes (29,7 % del total nacional), y el 78,2 % de los adultos mayores de Lima Metropolitana presenta algún problema de salud crónico, condición que exige seguimiento continuo.

### Primer segmento objetivo: Enfermeras o cuidadores de adulto mayor

El segmento lo integran los profesionales de enfermería colegiados en el Colegio de Enfermeros del Perú, a los que se suma un número no cuantificado de cuidadores técnicos e informales que trabajan de forma independiente. Este segmento constituye la base de usuarios operativos de Vitalita.

**Datos demográficos**

- **Edad:** entre 25 y 60 años.
- **Ocupación:** enfermeras particulares o cuidadores de adultos mayores.
- **Modalidad de trabajo:** trabajan principalmente con un adulto mayor, en turnos de 8 o 12 horas o bajo la modalidad cama adentro; una parte atiende a varios pacientes en turnos rotativos.

**Datos conductuales**

- **Dominio:** conocimientos básicos o especializados en el cuidado y seguimiento de adultos mayores, según su formación, y conocimientos básicos en el uso de dispositivos móviles y plataformas digitales.
- **Beneficios buscados:** optimizar la organización del cuidado, facilitar el registro del estado del adulto mayor y mantener organizada la información de citas, exámenes y actividades diarias.

**Interacción con la plataforma**

- **Frecuencia de uso:** uso constante durante la jornada para registrar actividades, controlar cambios en el estado del adulto mayor y consultar sus antecedentes.

### Segundo segmento objetivo: Familiares del adulto mayor

Cada adulto mayor bajo cuidado involucra al menos a un familiar responsable, por lo que este segmento crece en proporción directa al primero y a la población adulta mayor con necesidad de cuidado continuo.

**Datos demográficos**

- **Edad:** entre 20 y 70 años.
- **Ocupación:** diversa; por lo general, familiares responsables o que participan en el cuidado del adulto mayor.

**Datos conductuales**

- **Dominio:** conocimientos básicos en el uso de dispositivos móviles y plataformas digitales.
- **Beneficios buscados:** mantenerse informados sobre el estado y la evolución del adulto mayor y acceder de forma organizada a citas, exámenes y observaciones.

**Interacción con la plataforma**

- **Frecuencia de uso:** uso frecuente para consultar el estado del familiar y revisar los registros de la cuidadora.

# Capítulo II: Requirements Elicitation & Analysis

## 2.1. Competidores

Para el análisis de la competencia se identificaron tres soluciones vigentes que atienden, de forma parcial, necesidades relacionadas con el cuidado del adulto mayor. Ninguna resuelve de manera integral el flujo entre cuidadora, familiar y clínica que aborda Vitalita, por lo que se consideran competidores indirectos con ofertas parcialmente similares. Los tres fueron seleccionados por representar enfoques distintos del mercado: un servicio de cuidado domiciliario en el Perú, una aplicación de teleasistencia por geolocalización y un dispositivo físico de monitoreo con aplicación asociada.

### 2.1.1. Análisis competitivo

#### Competitive Analysis Landscape

#### ¿Por qué llevar a cabo este análisis?

Identificar qué necesidades del cuidado del adulto mayor ya están cubiertas por soluciones existentes y cuáles permanecen desatendidas, con el fin de delimitar la ventaja competitiva de Vitalita frente a alternativas de teleasistencia, monitoreo y contratación de personal.

<table border="1">
  <tr>
    <td valign="top"></td>
    <td valign="top"></td>
        <td valign="top"><br><img src="assets/images/others/vitalita-logo.png" width="100" alt="Vitalita"></td>
    <td valign="top">T-Cuido<br><img src="assets/images/others/tecuido-logo.png" width="100" alt="T-Cuido"></td>
    <td valign="top"><br><img src="assets/images/others/safe365-logo.png" width="100" alt="Safe365"></td>
    <td valign="top"><br><img src="assets/images/others/saveFamily-logo.png" width="100" alt="SaveFamily"></td>
  </tr>
  <tr>
    <td valign="top" rowspan="2">Perfil</td>
    <td valign="top">Overview</td>
    <td valign="top">Plataforma web que centraliza el historial clínico y el seguimiento diario del adulto mayor, compartido entre la cuidadora que registra y los familiares que consultan.</td>
    <td valign="top">Empresa peruana de cuidado domiciliario del adulto mayor con personal de enfermería propio y planes de suscripción.</td>
    <td valign="top">Aplicación española de teleasistencia gratuita basada en geolocalización e inteligencia artificial, operada desde Barcelona.</td>
    <td valign="top">Empresa española de smartwatches con GPS para menores y adultos mayores, con aplicación propia asociada.</td>
  </tr>
  <tr>
    <td valign="top">Ventaja competitiva ¿Qué valor ofrece a los clientes?</td>
    <td valign="top">Especialización en el flujo cuidadora–familiar–clínica, con generación automática de un informe consolidado del paciente ante emergencias.</td>
    <td valign="top">Asume la relación laboral del personal técnico y de enfermería, liberando a la familia de las obligaciones laborales peruanas.</td>
    <td valign="top">Teleasistencia sin costo, con botón de emergencia que moviliza recursos y alertas automáticas de zona y batería.</td>
    <td valign="top">Autonomía del adulto mayor sin depender de un smartphone: el dispositivo integra llamadas, SOS y monitoreo de salud.</td>
  </tr>
  <tr>
    <td valign="top" rowspan="2">Perfil de Marketing</td>
    <td valign="top">Mercado objetivo</td>
    <td valign="top">Enfermeras y cuidadoras independientes de adultos mayores en el Perú, y sus familiares directos.</td>
    <td valign="top">Familias peruanas que requieren cuidado domiciliario para un adulto mayor.</td>
    <td valign="top">Familias con adultos mayores. Presencia en 193 países y 8 idiomas.</td>
    <td valign="top">Familias con menores o adultos mayores con deterioro cognitivo o sensorial. Más de 200.000 familias usuarias.</td>
  </tr>
  <tr>
    <td valign="top">Estrategias de marketing</td>
    <td valign="top">Comunicación en grupos profesionales de enfermería y redes sociales, alianzas con agencias de cuidado y crecimiento por invitación: cada familiar invitado conoce el producto a través de la cuidadora.</td>
    <td valign="top">Comunicación dirigida a familias con adultos mayores, con presencia en redes sociales centrada en la profesionalización del cuidador.</td>
    <td valign="top">Crecimiento por invitación: el usuario agrega contactos y les envía un enlace de descarga por SMS, WhatsApp o correo.</td>
    <td valign="top">Venta por web propia y distribuidores externos, con alianzas con servicios de cuidado como Cuidum.</td>
  </tr>
  <tr>
    <td valign="top" rowspan="3">Perfil de Producto</td>
    <td valign="top">Productos &amp; Servicios</td>
    <td valign="top">Registro de citas y exámenes con evidencia fotográfica, reporte diario, recordatorios automáticos, panel de solo lectura para familiares e informe PDF exportable.</td>
    <td valign="top">Planes con monitoreo 24/7 y consultas de geriatría, psiquiatría, rehabilitación física o apoyo emocional; servicios de cuidado y acompañamiento.</td>
    <td valign="top">Seguimiento GPS en tiempo real, zonas seguras con notificación de entrada y salida, aviso de batería baja, chat, registro de actividad y botón SOS.</td>
    <td valign="top">Smartwatch con GPS, aviso de caída, botón SOS, videollamada, recordatorio de medicamentos y monitoreo de frecuencia cardíaca, presión y oxígeno.</td>
  </tr>
  <tr>
    <td valign="top">Precios &amp; Costos</td>
    <td valign="top">Freemium: S/ 0.<br>Pro: S/ 19,90 al mes o S/ 199 al año.<br>Agencia: S/ 59,90 al mes o S/ 599 al año.</td>
    <td valign="top">Planes semanales y mensuales de 8 o 12 horas. Tarifa de referencia: S/ 59,90.</td>
    <td valign="top">S/ 0. Aplicación gratuita.</td>
    <td valign="top">Entre €78 y €87 por dispositivo (aprox. S/ 340); plan de SIM propia opcional.</td>
  </tr>
  <tr>
    <td valign="top">Canales de distribución (Web y/o Móvil)</td>
    <td valign="top">Landing Page y Web Application.</td>
    <td valign="top">Sitio web.</td>
    <td valign="top">Android e iOS.</td>
    <td valign="top">Web propia, distribuidores externos y app en Google Play.</td>
  </tr>
  <tr>
    <td valign="top" rowspan="4">Análisis SWOT</td>
    <td valign="top">Fortalezas</td>
    <td valign="top">Centraliza el historial clínico y el seguimiento diario en un solo lugar, con informe consolidado para emergencias.</td>
    <td valign="top">Asume la relación laboral del personal de enfermería, eliminando el riesgo legal para la familia.</td>
    <td valign="top">Base de usuarios amplia y sin barrera de entrada, con más de 4 millones de descargas y 250.000 usuarios activos diarios.</td>
    <td valign="top">Producto físico que no depende de que el adulto mayor use un smartphone.</td>
  </tr>
  <tr>
    <td valign="top">Debilidades</td>
    <td valign="top">Producto sin trayectoria ni base de usuarios, que solo ofrece software sin servicios complementarios.</td>
    <td valign="top">No cuenta con un producto digital propio para el registro clínico del paciente.</td>
    <td valign="top">Resuelve la localización y seguridad, pero no el seguimiento clínico ni el registro de citas y exámenes.</td>
    <td valign="top">Los recordatorios de medicación son alarmas en el reloj, no un registro clínico consultable.</td>
  </tr>
  <tr>
    <td valign="top">Oportunidades</td>
    <td valign="top">Ausencia de una solución peruana especializada en el registro clínico del adulto mayor.</td>
    <td valign="top">Puede incorporar una plataforma digital apoyándose en su base actual de clientes.</td>
    <td valign="top">Su escala le permite ampliar funcionalidades hacia el registro de salud.</td>
    <td valign="top">Alianzas con servicios de cuidado domiciliario, como la que ya mantiene con Cuidum.</td>
  </tr>
  <tr>
    <td valign="top">Amenazas</td>
    <td valign="top">Resistencia de las cuidadoras a abandonar un método en papel que ya consideran práctico y confiable.</td>
    <td valign="top">Cuidadoras independientes que contratan directamente con las familias, sin intermediario.</td>
    <td valign="top">Dispositivos como SaveFamily cubren su misma función sin depender del smartphone del adulto mayor.</td>
    <td valign="top">Smartwatches genéricos con funciones similares a menor precio.</td>
  </tr>
</table>

### 2.1.2. Estrategias y tácticas frente a competidores.

A partir del análisis competitivo y de los SWOT elaborados para cada competidor, Mobvite plantea las siguientes estrategias preliminares para posicionar a Vitalita en el mercado.

#### Estrategias para afrontar las fortalezas de la competencia

Frente a la principal fortaleza de T-Cuido, que asume la relación laboral del personal de enfermería y elimina el riesgo legal para la familia, la startup no compite por proveer cuidadoras sino por dar herramientas a la cuidadora que ya está contratada. Esto se traduce en comunicar desde el Landing Page que la plataforma funciona con cualquier cuidadora, sea independiente o provista por una agencia, y en explorar alianzas con agencias de cuidado que puedan ofrecer la herramienta a su propio personal.
En el caso de Safe365, cuya adopción masiva se explica por su gratuidad, la respuesta consiste en reducir la fricción inicial mediante una versión freemium que permita gestionar un adulto mayor sin costo, reservando para la versión de pago la gestión de múltiples pacientes y la exportación del resumen de emergencia en PDF.
Ante SaveFamily, que tiene la ventaja de no depender del smartphone del adulto mayor, Vitalita compite en un terreno distinto y enfoca su comunicación en el historial consultable y en el informe para emergencias, funciones que un dispositivo de monitoreo no cubre.

#### Estrategias para aprovechar las debilidades de la competencia

El espacio más relevante es que ninguno de los tres competidores construye un historial clínico consultable del paciente: T-Cuido no cuenta con un producto digital de registro, Safe365 resuelve únicamente localización y los recordatorios de SaveFamily son alarmas en el dispositivo. Por ello la propuesta de valor de Vitalita se construye alrededor del registro de citas, exámenes y evolución diaria, priorizando en el roadmap el informe consolidado exportable, que no tiene equivalente entre las alternativas analizadas.
Un segundo espacio es que ninguna de las tres contempla un rol diferenciado para la cuidadora profesional, ya que todas se dirigen a la familia. Vitalita diseña en cambio su experiencia principal para quien genera la información y no solo para quien la consulta, levantando sus necesidades directamente de enfermeras y cuidadoras durante el proceso de needfinding.
El tercero es de menor alcance pero igualmente aprovechable: T-Cuido no publica sus precios, lo que dificulta la decisión de compra, de modo que publicar los planes de forma abierta en el Landing Page constituye una diferencia frente a un competidor directo en el mercado peruano.

#### Estrategias frente al contexto de oportunidades y amenazas

La principal amenaza identificada no proviene de la competencia sino del propio segmento, ya que las cuidadoras utilizan el Kardex en papel y lo consideran una herramienta práctica y confiable. La estrategia consiste entonces en partir de esa herramienta en lugar de proponer un modelo desconocido, diseñando el módulo de registro sobre la estructura del Kardex y comunicando la propuesta como la digitalización de un método existente.
A ello se suma la adaptación del cobro a los medios de pago habituales en el país, integrando una pasarela local que admite tarjetas, Yape, billeteras móviles y pago en efectivo, aspecto que las alternativas internacionales no contemplan. Los precios de cada plan se definieron por debajo de la disposición de pago expresada en las entrevistas.
Finalmente, la oportunidad de crecimiento por referido se aprovecha habilitando la invitación de familiares desde la cuenta de la cuidadora, dado que cada cuidadora incorpora a varios familiares y cada familiar constituye a su vez un canal hacia otras cuidadoras. En la misma línea se contempla explorar alianzas con clínicas geriátricas y aseguradoras como canal de adquisición de bajo costo.

#### Planes de Vitalita

|                                      | Freemium |   Pro    |  Agencia   |
| ------------------------------------ | :------: | :------: | :--------: |
| Precio mensual                       |   S/ 0   | S/ 19,90 |  S/ 59,90  |
| Precio anual                         |    —     |  S/ 199  |   S/ 599   |
| Adultos mayores                      |    1     | Hasta 3  |  Hasta 10  |
| Familiares por adulto mayor          |    2     |    5     | Ilimitados |
| Seguimiento diario, citas y exámenes |    ✔     |    ✔     |     ✔      |
| Resumen de emergencia en pantalla    |    ✔     |    ✔     |     ✔      |
| Exportación del resumen en PDF       |    —     |    ✔     |     ✔      |
| Recordatorios por correo             |    —     |    ✔     |     ✔      |
| Almacenamiento de evidencias         |  100 MB  |   2 GB   |   10 GB    |

El único entrevistado que estimó un monto indicó una disposición de pago cercana a S/ 40 mensuales, por lo que el plan Pro se ubica por debajo de ese umbral. El resumen de emergencia en pantalla se incluye en el plan gratuito de forma deliberada: la información clínica que puede ser decisiva en una emergencia no se condiciona al pago; lo que se cobra es la comodidad de exportarla.

## 2.2. Entrevistas

### 2.2.1. Diseño de entrevistas

En esta sección se presenta el diseño de las entrevistas dirigidas a los dos segmentos objetivo definidos en la sección 1.3: enfermeras y cuidadoras de adultos mayores, y familiares directos del adulto mayor. El objetivo es comprender cómo ambos segmentos gestionan actualmente el cuidado y el seguimiento del adulto mayor: cómo registran una cita médica, qué hacen con el resultado de un examen, de qué manera informan a la familia sobre el estado del paciente.

El cuestionario se elaboró partiendo de las características necesarias para construir los arquetipos de cada segmento. En consecuencia, las preguntas recogen tanto características objetivas (edad, género, distrito de residencia, estado civil, composición familiar y ocupación) como características subjetivas y de comportamiento (personalidad, habilidades, marcas e influencias, dispositivos de preferencia, canales digitales de interacción, objetivos, frustraciones y background).

Cada entrevista tiene una duración estimada de 20 a 30 minutos y se registra en vídeo, previa autorización del entrevistado obtenida al inicio de la grabación. Se considera de tres a cinco entrevistas por segmento objetivo. El registro de cada una se presenta en la sección 2.2.2.

---

## Segmento 1°: Enfermeras y Cuidadoras de adultos mayores

### Perfil y background

1. ¿Cuál es tu nombre completo y qué edad tienes?
2. ¿En qué distrito vives y en qué distrito trabajas?
3. Cuéntame tu formación: ¿eres enfermera titulada, técnica, o llegaste al cuidado por otro camino?
4. ¿Hace cuánto te dedicas al cuidado de adultos mayores y cómo empezaste?
5. ¿Con quién vives? ¿Tienes personas a tu cargo en casa?

### Rutina y tareas

6. Descríbeme un día completo de trabajo, desde que llegas hasta que te vas.
7. ¿Cuántos adultos mayores tienes a tu cargo hoy? Si es más de uno, ¿cómo organizas tu tiempo?
8. De todo lo que haces, ¿qué tarea es la más importante y cuál la que más tiempo te quita?
9. ¿Qué pasa cuando acompañas a tu paciente a una cita médica? Cuéntame la última vez.

### Registro de información

10. ¿Cómo llevas el registro de citas, exámenes y medicamentos? Si lo tienes a la mano, muéstramelo.
11. La última vez que te entregaron el resultado de un examen, ¿qué hiciste con ese papel?
12. ¿Te ha pasado que necesitabas un dato del paciente y no lo encontraste? ¿Qué pasó?
13. ¿Cómo haces para acordarte de las citas y de los medicamentos a tiempo?

### Comunicación con la familia

14. ¿Quiénes de la familia te piden información y con qué frecuencia?
15. Cuéntame cómo le informas a la familia al terminar tu turno.
16. ¿Ha habido algún malentendido con la familia por información del paciente? ¿Cómo se resolvió?
17. ¿Cuánto tiempo al día calculas que dedicas a responderle a la familia?

### Emergencias

18. Cuéntame la última emergencia que tuviste con un adulto mayor a tu cargo, paso a paso.
19. Cuando llegaste a la clínica, ¿qué información te pidieron y qué pudiste darles?
20. ¿Qué hubieras necesitado tener en la mano en ese momento?

### Tecnología y canales

21. ¿Qué celular usas, Android o iPhone? ¿Usas también computadora o tablet?
22. ¿Qué aplicaciones abres más en tu día? ¿Cuáles usas para el trabajo?
23. ¿Has usado alguna app de salud o de cuidado de pacientes? ¿Cómo te fue?
24. ¿Dónde te enteras de cosas de tu profesión: grupos de WhatsApp, Facebook, colegas, cursos?

### Objetivos, frustraciones y pago

25. ¿Qué es lo más frustrante de tu trabajo, eso que si pudieras eliminarías mañana?
26. ¿Qué te hace sentir que hiciste un buen trabajo al final del día?
27. ¿Dónde te ves profesionalmente en dos o tres años?
28. ¿Pagas hoy por alguna herramienta o servicio para tu trabajo? ¿Cuánto y por cuál?
29. Si existiera una herramienta que te ahorrara tiempo, ¿cuánto pagarías al mes y con qué método?

### Cierre

30. ¿Hay algo que no te pregunté y que crees que debería saber sobre tu trabajo?
31. ¿Conoces a otra cuidadora, o a algún familiar de un adulto mayor, que pueda conversar conmigo?

---

## Segmento 2°: Familiares del adulto mayor

### Necesidades durante el día

1. ¿Cómo es su participación en el cuidado de su familiar mayor de edad al contar con una enfermera o cuidadora? (Ejemplo: ¿usted ayuda con la movilidad o acompaña a las citas?)
2. ¿Qué aspectos del estado o cuidado del adulto mayor considera más importante conocer durante el día?
3. ¿Con qué frecuencia suele mantenerse informado sobre cómo se encuentra el adulto mayor?

### Seguimiento

4. Cuando ocurre algún cambio o alteración en el estado del adulto mayor, ¿cómo se entera de lo sucedido?

### Citas y exámenes

5. Cuando el adulto mayor asiste a una cita médica o terapia acompañado por la enfermera o cuidadora, ¿qué información espera recibir después de la cita?

### Información por parte de la enfermera

6. ¿Qué información suele proporcionarle la enfermera o cuidadora sobre lo ocurrido con el adulto mayor durante el día?
7. ¿De qué manera recibe actualmente información sobre el estado y evolución de su familiar mayor en el día y dónde queda registrada?
8. ¿Qué medio o tecnología usa para comunicarse con la cuidadora? (Especificar dispositivo móvil y medio).
9. Si la enfermera o cuidadora no se encuentra disponible, ¿qué información necesitaría tener para conocer el estado y los antecedentes recientes del adulto mayor?

### Disponibilidad de información

10. ¿Ha tenido alguna dificultad para acceder a información que necesitaba sobre el cuidado, una cita o un examen del adulto mayor? ¿Qué ocurrió?

### Cierre e invitación

11. ¿Cuál considera que es actualmente la mayor dificultad para mantenerse informado sobre el cuidado y estado del adulto mayor?
12. Si pudiera mejorar una sola cosa de la forma en que actualmente recibe o consulta información sobre el adulto mayor, ¿qué cambiaría?
13. ¿Cómo cree que cambiaría su experiencia si pudiera consultar en un solo lugar el seguimiento, las citas, los exámenes y la información registrada por la enfermera o cuidadora?

### 2.2.2. Registro de entrevistas

## Primer Segmento Objetivo: Enfermeras o Cuidadores de adulto mayor

### Entrevista 1

| Campo               | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**      | ![Entrevista 1](assets/images/interviews/interview-1.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Inicia**          | 0:00                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| **Duración**        | 23:55                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Nombre completo** | Margarita Isabel Chang Lamaure                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Edad**            | 50 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Distrito**        | San Miguel                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Resumen**         | Margarita Chang Lamaure es enfermera titulada, reside en San Miguel y trabaja en el Hospital Naval. Tiene más de veinte años de experiencia asistencial con pacientes geriátricos, actividad que desarrolló en paralelo a su trabajo en clínica. Vive con su hija; sus padres, de edad avanzada, viven de forma independiente. Margarita señaló que el cuidado a domicilio se organiza igual que el hospitalario. La jornada inicia con el relevo del reporte de la enfermera saliente, seguido de los controles básicos, con énfasis en presión arterial y glucosa, dado que los pacientes suelen cursar con hipertensión y diabetes. Identificó el aseo y el cuidado integral como la tarea que más tiempo le demanda, y desarrolló con detalle la prevención de úlceras por presión: los cambios posturales deben hacerse cada dos o tres horas, y de no cumplirse la lesión progresa hasta la necrosis del tejido, lo que exige hospitalización y curaciones cada doce horas. Sus pacientes se encuentran bajo cuidado continuo de 24 horas. Para el registro utiliza el **Kardex**, un formato que organiza por día y horario los medicamentos del paciente, permite marcar cada administración y evitar duplicidades, y donde también anota interconsultas, citas pendientes y resultados de exámenes alterados. Lo describió como ordenado, simplificado y objetivo, y es el documento que lleva a las citas médicas, ya que el médico solicita el historial de controles. Los resultados de laboratorio llegan al familiar de forma automática desde la clínica o el seguro, y ella los traslada al Kardex. Indicó que no ha perdido información, ya que los datos del paciente los maneja el familiar responsable. El reporte a la familia se entrega a diario, generalmente hacia media tarde, al hijo o hija con quien se realizó el contrato, y le toma unos veinte minutos. Describió a estos familiares como dedicados y responsables. No ha tenido malentendidos propios, aunque conoce casos entre colegas originados en información transmitida parcialmente por el personal doméstico. Ante una emergencia contacta al familiar y al servicio del seguro, y acompaña al paciente, ya que es quien conoce las circunstancias del episodio y complementa la información que el adulto mayor no siempre logra explicar. Utiliza un teléfono Huawei con Android, no usa tablet y emplea la computadora de manera ocasional. Las aplicaciones que más abre son de movilidad, entre ellas inDrive, que usa para trasladarse y para llevar a sus pacientes. Nunca ha utilizado una aplicación de salud o cuidado de pacientes. Se informa profesionalmente por grupos de WhatsApp del Colegio de Enfermeros, la Federación, el sindicato y su departamento hospitalario, donde se difunden cursos y congresos con actualización cada seis meses. No identificó frustraciones asociadas a la carrera en sí. Al consultarle por lo tedioso o automatizable, ubicó la dificultad en la falta de materiales e infraestructura: escasez de camas geriátricas y colchones antiescaras, y familias sin recursos para cubrir insumos de alto consumo, lo que la obliga a adaptar materiales. Consultada sobre una herramienta que le ahorrara tiempo, propuso por iniciativa propia **digitalizar el Kardex en una tablet** en lugar de mantenerlo en físico, por considerarlo más práctico. Estimó una disposición de pago de aproximadamente **40 soles mensuales**, señalando no tener referencia de precios de este tipo de herramienta. |
| **URL**             | [Ver entrevistas del primer segmento](https://upcedupe-my.sharepoint.com/:v:/g/personal/u20241d945_upc_edu_pe/IQAxld5K47ijTpHtYLdQFH6LAQBChjkcWtRTLXKJXXcbEDk?e=5UQgmq&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

---

### Entrevista 2

| Campo               | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**      | ![Entrevista 2](assets/images/interviews/interview-2.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Inicia**          | 23:55                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Duración**        | 16:40                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Nombre completo** | Janet Esperanza Lopez Alvaro                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Edad**            | 52 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Distrito**        | Independencia                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Resumen**         | La entrevistada es cuidadora de adultos mayores y vive en Independencia. Durante su jornada realiza el monitoreo de signos vitales, alimentación, administración de medicamentos, higiene, cambio de pañales y terapias de movilidad. Para pacientes postrados, también se encarga de su alimentación mediante sonda y de trasladarlos a citas médicas. Para realizar el seguimiento utiliza un cuaderno donde registra la presión, saturación y temperatura, además de una pizarra para los medicamentos. Ante cambios o emergencias, coordina con profesionales de salud y comunica la situación a los familiares. Para las citas, utiliza sus apuntes y también registra las fechas en su celular. La comunicación con los familiares se realiza principalmente por móvil, utilizando un Motorola G8, de manera presencial y mediante WhatsApp, donde cuentan con un grupo familiar. La principal dificultad no está en el seguimiento, sino en movilizar al adulto mayor y trasladarlo ante una emergencia, especialmente cuando no cuentan con alguien que pueda ayudar con el transporte. Finalmente, considera que una herramienta digital para registrar y consultar el seguimiento diario le ayudaría significativamente en su trabajo y estaría dispuesta a utilizarla. |
| **URL**             | [Ver entrevistas del primer segmento](https://upcedupe-my.sharepoint.com/:v:/g/personal/u20241d945_upc_edu_pe/IQAxld5K47ijTpHtYLdQFH6LAQBChjkcWtRTLXKJXXcbEDk?e=5UQgmq&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

---

### Entrevista 3

| Campo               | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**      | ![Entrevista 3](assets/images/interviews/interview-3.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Inicia**          | 40:35                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Duración**        | 6:08                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **Nombre completo** | Carlos Angeles Iparaguirre                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Edad**            | 25 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Distrito**        | Ventanilla                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Resumen**         | Carlos Ángeles, cuidador de un adulto mayor, explicó que su rutina diaria comienza evaluando el estado general del paciente, tomando sus signos vitales, administrando los medicamentos correspondientes y realizando las terapias prescritas. Señaló que debe prestar especial atención a aspectos como la presión arterial, posibles síntomas relacionados con enfermedades previas y también al estado de ánimo del adulto mayor. Cuando detecta alguna alteración importante, primero informa a la familia y, dependiendo de la situación y de las indicaciones médicas existentes, administra el tratamiento correspondiente o coordina la atención médica. En relación con el seguimiento médico, comentó que las citas suelen formar parte de una rutina conocida, pero que recordar los resultados de exámenes más específicos puede resultar complicado. Para evitar perder información, acostumbra realizar anotaciones o utilizar una agenda. Asimismo, utiliza alarmas y recordatorios en su celular para recordar citas, terapias y otras actividades programadas del paciente. Respecto a la comunicación con los familiares, indicó que procura mantenerlos informados sobre cualquier cambio en el estado del adulto mayor, ya que considera que deben conocer toda la información relevante del paciente. Los principales medios que utiliza para comunicarse son llamadas telefónicas y mensajes de texto. También señaló que, en caso de una emergencia en la que él no se encuentre presente, los familiares cuentan con la información necesaria para actuar sin depender exclusivamente de su presencia. Una de las principales dificultades identificadas durante la entrevista es que, cuando el estado del adulto mayor cambia, también se modifica su rutina de cuidado y aumenta la cantidad de actividades, medicamentos o indicaciones que debe recordar. Carlos considera que podría mejorar especialmente la forma en que organiza sus notas y recordatorios, debido a que algunas alarmas no permiten identificar claramente a qué actividad corresponden. Finalmente, manifestó que una herramienta digital orientada al seguimiento de citas, tratamientos, medicamentos y terapias podría agilizar su trabajo y disminuir el riesgo de olvidar actividades importantes para el cuidado del adulto mayor. |
| **URL**             | [Ver entrevistas del primer segmento](https://upcedupe-my.sharepoint.com/:v:/g/personal/u20241d945_upc_edu_pe/IQAxld5K47ijTpHtYLdQFH6LAQBChjkcWtRTLXKJXXcbEDk?e=5UQgmq&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

---

## Segundo Segmento Objetivo: Familiares del adulto mayor

### Entrevista 1

| Campo               | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**      | ![Entrevista 1-2](assets/images/interviews/Entrevista1-2.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Inicia**          | 46:43                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Duración**        | 14:24                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Nombre completo** | Mateo Monge Medina                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Edad**            | 25 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Distrito**        | Surquillo                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Resumen**         | Mateo Monge Medina, de 25 años, reside en el distrito de Surquillo y participa activamente en el cuidado de su abuela, distribuyendo las responsabilidades entre sus familiares, una tía enfermera y un fisioterapeuta. Entre sus principales necesidades se encuentra el seguimiento de la presión arterial, los horarios de administración de medicamentos, la alimentación y los resultados de los exámenes médicos. Señala que una de las mayores dificultades es identificar con precisión las alteraciones en el estado de salud de su abuela, debido a sus limitaciones para comunicar sus síntomas. Actualmente, la información se registra mediante WhatsApp, anotaciones en papel y documentos impresos, lo que dificulta su organización y posterior consulta. Considera que una plataforma digital que centralice las citas médicas, los exámenes, la medicación y los registros diarios facilitaría considerablemente el seguimiento del adulto mayor. Asimismo, destaca la importancia de contar con una interfaz sencilla, intuitiva y accesible para familiares de diferentes edades y niveles de familiaridad con la tecnología. |
| **URL**             | [Ver entrevista 1](https://upcedupe-my.sharepoint.com/:v:/g/personal/u20241d945_upc_edu_pe/IQAxld5K47ijTpHtYLdQFH6LAeUaY84X9IPrwjL9XLkTbqc?e=4QdsAO&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

---

### Entrevista 2

| Campo               | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**      | ![Entrevista 2-2](assets/images/interviews/Entrevista2-2.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Inicia**          | 1:01:27                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Duración**        | 11:53                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **Nombre completo** | Kendra Kyara Lust Mamani                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Edad**            | 24 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Distrito**        | San Borja                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Resumen**         | Kendra, de 24 años, familiar de una adulta mayor bajo el cuidado de una cuidadora en San Borja, explicó que su participación en el cuidado es limitada debido a su jornada laboral, por lo que delega gran parte de la atención diaria en la cuidadora, quien permanece con su madre casi las 24 horas. Señaló que se mantiene informada principalmente a través de mensajes de WhatsApp que intercambia con la cuidadora por las mañanas o en las noches, y ocasionalmente mediante llamadas o videollamadas cuando su disponibilidad lo permite. Indicó que los aspectos que más le preocupan durante el día son si su madre comió, si tomó sus medicinas y si presentó algún síntoma o incidente, como una caída. En cuanto al seguimiento médico, comentó que cuando ocurre algún cambio en el estado de su madre, la cuidadora le avisa por mensaje, y opta por llamarla directamente solo si la situación es grave. Después de una cita médica, espera recibir información sobre lo que indicó el doctor, la evolución del tratamiento y si hay algún cambio de medicina, la cual generalmente le llega también por WhatsApp, junto con fotos de documentos o resultados. Uno de los principales problemas identificados es la dispersión de la información: los datos quedan repartidos entre mensajes, fotos y llamadas, sin un orden claro, lo que dificulta encontrarlos cuando se necesitan. Kendra relató un caso puntual en el que perdieron cerca de dos días buscando unos resultados de análisis de sangre que la cuidadora le había enviado por WhatsApp, sin poder ubicarlos entre la gran cantidad de conversaciones. Además, mencionó que si la cuidadora no estuviera disponible, necesitaría conocer datos como las medicinas que toma su madre, los horarios, los análisis realizados y dónde se guardan los documentos, información que hoy no tiene centralizada. Finalmente, indicó que la mayor dificultad actual es la falta de un solo lugar donde consultar toda la información sin depender de que la cuidadora se acuerde de comunicársela. Considera que contar con un sistema donde pueda ingresar directamente a revisar el estado, las citas y los exámenes de su madre le ahorraría tiempo, reduciría su estrés y le permitiría actuar con mayor rapidez ante cualquier eventualidad, sin tener que armar la información desde cero en cada emergencia. |

| Campo   | Información                                                                                                                                                                                                                                                                                                                                 |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **URL** | [Ver entrevista 2](https://upcedupe-my.sharepoint.com/:v:/g/personal/u20241d945_upc_edu_pe/IQAxld5K47ijTpHtYLdQFH6LAeUaY84X9IPrwjL9XLkTbqc?e=4QdsAO&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D) |

---

### Entrevista 3

| Campo               | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**      | ![Entrevista 3-2](assets/images/interviews/Entrevista3-2.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Inicia**          | 1:13:03                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Duración**        | 7:58                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **Nombre completo** | Vicky Jovanna Rujupanky                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Edad**            | 43 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Distrito**        | Independencia                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Resumen**         | Vicky Jovanna Rujupanky, de 43 años, tiene experiencia en el cuidado de su abuelita, quien contaba con una cuidadora. Su participación consistía principalmente en supervisar su cuidado y apoyar en su movilidad. Los aspectos de salud que consideraba más importantes eran la presión arterial y la saturación, por lo que procuraba recibir información diariamente. La cuidadora era quien informaba sobre cualquier cambio en el estado de salud y la comunicación se realizaba principalmente mediante WhatsApp y mensajes de texto. También se registraba información en un cuaderno. Sin embargo, acceder a documentos médicos como historias clínicas o epicrisis resultaba complicado y tedioso, por lo que dependían principalmente de la cuidadora. Finalmente, consideró que una aplicación centralizada donde pudiera consultar el seguimiento diario, citas, exámenes y resultados sería muy útil, ya que facilitaría el acceso a la información. |
| **URL**             | [Ver entrevista 3](https://upcedupe-my.sharepoint.com/:v:/g/personal/u20241d945_upc_edu_pe/IQAxld5K47ijTpHtYLdQFH6LAeUaY84X9IPrwjL9XLkTbqc?e=4QdsAO&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

### 2.2.3. Análisis de entrevistas

#### Primer segmento: Enfermeras o cuidadores de adulto mayor (n = 3)

| Característica                             | Resultado                                                      |                        Porcentaje |
| ------------------------------------------ | -------------------------------------------------------------- | --------------------------------: |
| Rango de edad                              | 25 a 52 años; dos de tres entrevistados superan los 50 años    |                67 % mayores de 50 |
| Distrito                                   | San Miguel, Independencia y Ventanilla                         | 100 % Lima Metropolitana y Callao |
| Formación                                  | Una enfermera titulada y dos cuidadores sin título profesional |                     33 % titulada |
| Sistema operativo del celular              | Android (Huawei, Motorola) en los casos reportados             |     100 % de los casos reportados |
| Registro de información en papel           | Kardex, cuaderno, pizarra o agenda                             |                             100 % |
| Uso del celular para recordar actividades  | Alarmas o fechas en el celular                                 |                              67 % |
| Comunicación con la familia                | WhatsApp, llamadas y mensajes de texto                         |       100 % por medios informales |
| Uso previo de aplicaciones de salud        | Ninguno reportado                                              |                               0 % |
| Disposición a usar una herramienta digital | Todos la consideran útil                                       |                             100 % |

**Hallazgos principales.** El registro en papel es universal en el segmento, lo que confirma que Vitalita compite contra un hábito y no contra otro producto. El Kardex aparece como la estructura de referencia del personal de enfermería, por lo que el módulo de registro debe inspirarse en él. La dificultad común no es solo registrar, sino recordar: cuando el estado del paciente cambia, aumentan las indicaciones y las alarmas genéricas del celular no permiten distinguir a qué actividad corresponden.

#### Segundo segmento: Familiares del adulto mayor (n = 3)

| Característica                                     | Resultado                                                                                            |               Porcentaje |
| -------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | -----------------------: |
| Rango de edad                                      | 24 a 43 años                                                                                         |                        — |
| Distrito                                           | San Borja, Independencia y Surquillo                                                                 | 100 % Lima Metropolitana |
| Uso de WhatsApp como canal de comunicación         | Los tres entrevistados utilizan WhatsApp para mantenerse informados                                  |                    100 % |
| Información dispersa entre mensajes, fotos y papel | Dos entrevistados reportan dificultades relacionadas con la dispersión de información                |                     67 % |
| Dificultad para acceder a documentos médicos       | Problemas para localizar o conseguir resultados de exámenes, registros de citas e historias clínicas |                    100 % |
| Interés en un lugar único de consulta              | Los tres entrevistados consideran útil una plataforma que centralice la información                  |                    100 % |
| Frecuencia de seguimiento del adulto mayor         | Los tres entrevistados se mantienen informados diariamente                                           |                    100 % |

**Hallazgos principales.** Los familiares necesitan mantenerse
informados sobre el estado de salud del adulto mayor,
especialmente en relación con la administración de medicamentos,
los signos vitales, las citas médicas y los resultados de
exámenes.

WhatsApp constituye un canal habitual de comunicación entre
los familiares y las cuidadoras. Sin embargo, la distribución
de información entre conversaciones, fotografías, anotaciones
y documentos físicos dificulta su organización y recuperación.
Esta problemática se evidencia en el caso de una entrevistada
que necesitó aproximadamente dos días para localizar un
resultado de laboratorio y en el caso de Mateo, cuya familia
presenta dificultades para encontrar documentos de citas
anteriores.

Asimismo, se identificaron dificultades para acceder a
documentación médica emitida por establecimientos de salud,
como historias clínicas e informes hospitalarios.

Los tres entrevistados consideran beneficiosa una solución
digital que permita centralizar y consultar la información
del adulto mayor. También se identificó la necesidad de
proporcionar una interfaz intuitiva, con accesos sencillos
a los registros más relevantes, considerando los distintos
niveles de familiaridad de los usuarios con la tecnología.

Los resultados respaldan la propuesta de valor de Vitalita
y orientan el desarrollo de funcionalidades relacionadas
con el historial del adulto mayor, el seguimiento diario,
la gestión de medicamentos y la consulta de información
por parte de familiares autorizados.

Los porcentajes presentados corresponden exclusivamente
a la muestra de tres entrevistados y no representan una
generalización estadística de la población objetivo.

## 2.3. Needfinding

### 2.3.1. User Personas

**Primer segmento objetivo:**
![User Persona Andrea](assets/images/figures/UserPersona-Andrea.png)

**Segundo segmento objetivo:**
![User Persona Renzo](assets/images/figures/UserPersona-Renzo.png)

### 2.3.2. User Task Matrix

**Primer segmento objetivo:**
![User Task Matrix Andrea](assets/images/figures/UserTaskM-Andrea.png)

**Segundo segmento objetivo:**
![User Task Matrix Renzo](assets/images/figures/UserTaskM-Renzo.png)

### 2.3.3. User Journey Mapping.

El Journey Mapping conecta los hallazgos de entrevistas con los momentos críticos de cada segmento. Las oportunidades identificadas se convierten en historias del Product Backlog.

Cada tabla se acompaña de su diagrama. El puntaje del 1 al 5 que usa el diagrama es una lectura cualitativa de la emoción registrada en la tabla, no una medición; las acciones se abrevian para que sean legibles.

#### Enfermera o cuidadora

| Etapa                | Acción                                           | Necesidad o dificultad                                        | Emoción      | Oportunidad para Vitalita                                  |
| -------------------- | ------------------------------------------------ | ------------------------------------------------------------- | ------------ | ---------------------------------------------------------- |
| Inicio del turno     | Revisa cuadernos, mensajes y pendientes          | La información está distribuida y puede quedar desactualizada | Preocupación | Resumen único por adulto mayor y recordatorios priorizados |
| Registro diario      | Anota signos vitales, medicación y observaciones | Repetición de datos y riesgo de omisiones                     | Tensión      | Formularios guiados, validación y línea de tiempo          |
| Coordinación clínica | Registra citas, exámenes y evidencias            | Resultados y fotografías quedan en canales distintos          | Sobrecarga   | Historial clínico centralizado con evidencias              |
| Comunicación         | Informa novedades a familiares                   | Debe responder las mismas preguntas varias veces              | Fatiga       | Panel familiar de solo lectura y notificaciones            |
| Emergencia           | Busca antecedentes relevantes                    | El acceso manual consume tiempo crítico                       | Urgencia     | Resumen de emergencia exportable en PDF                    |

![Journey de la cuidadora](assets/images/ux/journey-caregiver.png)

_Figura 4. Journey Map de la enfermera o cuidadora._

#### Familiar del adulto mayor

| Etapa               | Acción                                    | Necesidad o dificultad                               | Emoción       | Oportunidad para Vitalita                                    |
| ------------------- | ----------------------------------------- | ---------------------------------------------------- | ------------- | ------------------------------------------------------------ |
| Invitación          | Recibe acceso de la cuidadora             | Necesita confiar en el origen y alcance del acceso   | Cautela       | Registro mediante código de invitación y permisos explícitos |
| Consulta diaria     | Pregunta por el estado del adulto mayor   | Depende de llamadas o mensajes sin contexto completo | Ansiedad      | Dashboard actualizado de solo lectura                        |
| Seguimiento clínico | Revisa citas, exámenes y medicación       | La información histórica es difícil de comparar      | Incertidumbre | Historial filtrable por fecha y categoría                    |
| Cambio relevante    | Espera aviso de una novedad               | Puede enterarse tarde de un evento importante        | Preocupación  | Notificaciones dentro de la aplicación                       |
| Emergencia          | Comparte antecedentes con personal médico | Debe reunir datos desde varias fuentes               | Urgencia      | Resumen clínico consolidado y exportable                     |

![Journey del familiar](assets/images/ux/journey-family.png)

_Figura 5. Journey Map del familiar del adulto mayor._

### 2.3.4. Empathy Mapping.

### **Primer segmento objetivo:**

![Empathy Mapping Andrea](assets/images/figures/EmpMap-Andrea.png)

### **Segundo segmento objetivo:**

![Empathy Mapping Renzo](assets/images/figures/EmpMap-Renzo.png)

## 2.4. Big Picture EventStorming.

![Big Picture EventStorming](assets/images/diagrams/bigevent.png)

El Big Picture Event Storming de **Vitalita** permite representar de manera visual los principales procesos de negocio identificados durante el análisis del proyecto. Esta técnica se utiliza para comprender el dominio de la solución a partir de los eventos relevantes que ocurren dentro del sistema, priorizando los hechos del negocio por encima de detalles técnicos de implementación.

Vitalita es una aplicación orientada al cuidado y seguimiento de adultos mayores. Su propósito principal es centralizar la información relacionada con citas médicas, exámenes, signos vitales, medicación, terapias, estado diario y observaciones del paciente. De esta manera, la cuidadora o enfermera puede registrar información de forma organizada, mientras que los familiares pueden consultar el estado del adulto mayor sin depender únicamente de llamadas, mensajes de WhatsApp o registros físicos.

En el Event Storming se identificaron como actores principales a la **cuidadora o enfermera**, quien cumple el rol operativo dentro de la plataforma, y al **familiar directo**, quien accede principalmente a la información registrada. También se reconoce la participación externa de **clínicas u hospitales**, ya que el sistema contempla la generación de un informe PDF con el historial del adulto mayor para ser utilizado en situaciones de emergencia médica.

Como resultado de esta primera exploración se identificaron cinco agrupaciones candidatas de procesos: Descubrimiento y Acceso, Gestión de Adultos Mayores, Registros de Salud y Seguimiento Diario, Seguimiento Familiar y Emergencias, y Suscripciones y Pagos. Estas agrupaciones constituyen una primera aproximación que se refina en el Design-Level EventStorming de la sección 4.6.1, donde se consolidan los bounded contexts definitivos.

Entre los eventos de dominio más importantes se encuentran: **Adulto mayor registrado**, **Estado diario registrado**, **Signos vitales registrados**, **Medicación registrada**, **Cita médica registrada**, **Examen registrado**, **Evidencia fotográfica adjuntada**, **Familiar notificado**, **Emergencia reportada**, **Informe PDF generado** y **Suscripción activada**. Estos eventos representan hechos significativos dentro del negocio y permiten comprender cómo evoluciona la información del adulto mayor dentro de la plataforma.

Asimismo, se identificaron reglas de negocio relevantes. Por ejemplo, cuando se registra un adulto mayor, el sistema debe permitir asociar familiares responsables con acceso de solo lectura. Cuando se registra una actividad próxima o pendiente, como una cita médica, terapia o examen, el sistema debe generar recordatorios automáticos. Del mismo modo, cuando se detecta una emergencia, se debe generar un informe PDF con el historial completo del paciente. Estas reglas permiten conectar eventos con nuevos comandos y muestran cómo ciertas acciones del usuario pueden activar procesos automáticos del sistema.

Durante el análisis se detectaron tres hotspots, resueltos posteriormente en el diseño. El primero correspondía a los permisos de cada rol, definidos luego como un rol operativo para la cuidadora y un rol de solo lectura para el familiar. El segundo, al canal de notificaciones, resuelto mediante notificaciones dentro de la aplicación y correo electrónico. El tercero, a la pasarela de pagos, resuelto con Culqi por su soporte de tarjetas, Yape y pago en efectivo en el mercado peruano.

## 2.5. Ubiquitous Language.

El presente glosario reúne los términos del dominio del cuidado del adulto mayor que el equipo utiliza de forma consistente en la documentación, el modelado y la implementación de Vitalita. Los términos provienen del análisis del dominio y de las entrevistas realizadas a enfermeras y cuidadoras, y su definición busca eliminar ambigüedades en la comunicación entre los miembros del equipo y los stakeholders.

#### **1\. Stakeholders & Roles**

- **Caregiver (Cuidadora):** Persona encargada del cuidado diario de un adulto mayor. Es quien registra la información en la plataforma. Puede tener a su cargo más de un adulto mayor de forma simultánea.
- **Nurse (Enfermera):** Profesional de enfermería, titulada o técnica, que brinda cuidado especializado al adulto mayor y aplica registros formales propios de su profesión.
- **Older Adult (Adulto mayor):** Persona de 60 años a más que recibe cuidado y cuyo seguimiento se registra en la plataforma.
- **Family Member (Familiar):** Pariente directo del adulto mayor que accede al seguimiento en modalidad de solo lectura. Un mismo adulto mayor puede tener más de un familiar con acceso.
- **Primary Family Contact (Familiar responsable):** Familiar con quien se establece el acuerdo de cuidado y que actúa como contacto principal ante emergencias.

#### **2\. Funcionalidades de la Plataforma**

- **Register Older Adult (Registro de adulto mayor):** Proceso mediante el cual la cuidadora incorpora a un adulto mayor a la plataforma con sus datos básicos de cuidado.
- **Register Medical Appointment (Registro de cita médica):** Proceso mediante el cual se registra una cita con tipo, fecha, resultado y notas de la cuidadora.
- **Register Medical Exam (Registro de examen):** Proceso mediante el cual se registra un examen indicado al adulto mayor, con la posibilidad de adjuntar evidencia fotográfica del resultado.
- **Daily Report (Reporte diario):** Registro del estado del adulto mayor durante la jornada, que incluye funciones vitales, observaciones y estado de ánimo.
- **Family Dashboard (Panel familiar):** Vista de solo lectura mediante la cual el familiar consulta el seguimiento del adulto mayor sin depender de que la cuidadora se lo comunique.
- **Automatic Reminder (Recordatorio automático):** Aviso generado por la plataforma sobre citas próximas, terapias y resultados de exámenes pendientes.
- **Emergency Report (Informe de emergencia):** Documento exportable que consolida el historial del adulto mayor para ser presentado ante el personal clínico.
- **Family Invitation (Invitación de familiar):** Proceso mediante el cual la cuidadora otorga a un familiar acceso de solo lectura al seguimiento de un adulto mayor.
- **Subscription Plan (Plan de suscripción):** Modalidad de pago recurrente mediante la cual la cuidadora accede a las funcionalidades de la plataforma.

#### **3\. Otros conceptos del dominio**

- **Kardex:** Registro utilizado por el personal de enfermería que organiza por día y horario los medicamentos del paciente, permitiendo marcar cada administración y evitar duplicidades. Incluye también interconsultas y resultados alterados.
- **Medical History (Historial clínico):** Conjunto acumulado de citas, exámenes, resultados y tratamientos del adulto mayor.
- **Vital Signs (Funciones vitales):** Indicadores básicos del estado del paciente, entre ellos presión arterial, saturación de oxígeno, frecuencia cardíaca y temperatura.
- **Blood Pressure (Presión arterial):** Función vital de control prioritario en pacientes geriátricos, dada la prevalencia de hipertensión.
- **Oxygen Saturation (Saturación):** Nivel de oxígeno en sangre, controlado de forma rutinaria en el seguimiento diario.
- **Blood Glucose (Glucosa):** Nivel de azúcar en sangre, medido con glucómetro en pacientes diabéticos.
- **Chronic Disease (Enfermedad crónica):** Condición de larga duración que requiere control permanente, como hipertensión o diabetes.
- **Medication Schedule (Horario de medicación):** Distribución por día y hora de los medicamentos que el adulto mayor debe tomar.
- **Interconsultation (Interconsulta):** Derivación del adulto mayor a un especialista distinto de su médico tratante.
- **Shift Handover (Relevo de turno):** Transferencia de información entre la cuidadora saliente y la entrante sobre el descanso, las funciones vitales y los eventos ocurridos.
- **Continuous Care (Cuidado continuo):** Modalidad en la que el adulto mayor recibe atención las veinticuatro horas mediante turnos rotativos.
- **Bedridden Patient (Paciente postrado):** Adulto mayor que no puede movilizarse por sí solo y requiere asistencia total, incluyendo alimentación por sonda en algunos casos.
- **Postural Change (Cambio postural):** Movilización del paciente encamado, realizada cada dos o tres horas para prevenir lesiones por presión.
- **Pressure Ulcer (Úlcera por presión, escara):** Lesión de la piel producida por la presión prolongada sobre una zona del cuerpo por falta de movilización.
- **Body Mechanics (Mecánica corporal):** Técnica de movilización del paciente que evita lesiones tanto en el adulto mayor como en la cuidadora.
- **Mobility Therapy (Terapia de movilidad):** Ejercicios indicados al adulto mayor para conservar o recuperar su capacidad de movimiento.
- **Dietary Regimen (Régimen dietético):** Pauta de alimentación indicada al adulto mayor según su condición de salud.
- **Fall Risk (Riesgo de caída):** Probabilidad elevada de caída en el adulto mayor debido a la pérdida de estabilidad propia de la edad.
- **Epicrisis (Epicrisis):** Documento clínico que resume el diagnóstico, la evolución y el tratamiento del paciente tras una atención médica.

# Capítulo III: Requirements Specification

## 3.1. User Stories

### Epics

| Epic ID | Epic                                              | Alcance                                                                                         |
| ------- | ------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| EP01    | Descubrimiento de servicios y acceso de usuarios  | Landing Page, idioma, términos, registro, inicio de sesión y acceso de cuidadoras y familiares. |
| EP02    | Gestión de adultos mayores y perfiles             | Registro de adultos mayores, perfiles, familiares autorizados y gestión de múltiples pacientes. |
| EP03    | Registros de salud y seguimiento diario           | Reportes diarios, signos vitales, medicación, citas, exámenes, evidencias y terapias.           |
| EP04    | Seguimiento familiar, planificación y emergencias | Panel familiar, historial, calendario, recordatorios, notificaciones y resumen de emergencia.   |
| EP05    | Gestión de suscripciones y pagos                  | Planes, suscripción, pagos y estado de la suscripción.                                          |
| EP06    | Servicios RESTful de Vitalita API                 | Technical Stories para los endpoints de cada bounded context.                                   |

### User Stories

| User Story ID | Título                                                      | Descripción                                                                                                                                                                                                            | Criterios de Aceptación                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Epic ID |
| ------------- | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| US01          | Conocer la propuesta de valor de Vitalita                   | Como visitante, deseo conocer el propósito y los beneficios de Vitalita para determinar si la solución responde a mis necesidades de seguimiento del cuidado de un adulto mayor.                                       | **Escenario 1: Consulta general del servicio**<br>**Given** un visitante accede al sitio público de Vitalita<br>**When** consulta la información general del servicio<br>**Then** la información presenta el problema que aborda Vitalita, los segmentos a los que se dirige y los beneficios principales de la solución.<br><br>**Escenario 2: Identificación con un segmento objetivo**<br>**Given** un visitante pertenece al segmento de cuidadoras, enfermeras o familiares de un adulto mayor<br>**When** revisa la propuesta de valor del servicio<br>**Then** puede identificar cómo Vitalita contribuye a organizar el seguimiento y a centralizar la información del adulto mayor.                                                                                                                                 | EP01    |
| US02          | Consultar las funcionalidades principales                   | Como visitante, deseo conocer las funcionalidades principales de Vitalita para comprender qué actividades de cuidado y seguimiento puede apoyar la plataforma.                                                         | **Escenario 1: Revisión de capacidades del producto**<br>**Given** un visitante consulta la información funcional de Vitalita<br>**When** revisa las capacidades disponibles<br>**Then** se describen el registro de adultos mayores, citas, exámenes, seguimiento diario, recordatorios, acceso familiar e informe de emergencia.<br><br>**Escenario 2: Diferenciación de responsabilidades**<br>**Given** un visitante revisa las funcionalidades del servicio<br>**When** compara las acciones disponibles para cuidadoras y familiares<br>**Then** la información distingue que la cuidadora registra el seguimiento y que el familiar accede principalmente en modalidad de consulta.                                                                                                                                   | EP01    |
| US03          | Consultar los planes del servicio                           | Como visitante, deseo conocer los planes de Vitalita para evaluar las condiciones de acceso antes de registrarme o contratar una suscripción.                                                                          | **Escenario 1: Consulta de alternativas de suscripción**<br>**Given** un visitante evalúa contratar Vitalita<br>**When** consulta los planes disponibles<br>**Then** puede conocer las modalidades vigentes, sus condiciones de uso y las capacidades asociadas a cada plan.<br><br>**Escenario 2: Identificación de modalidad freemium**<br>**Given** un visitante busca probar Vitalita sin contratar inicialmente un plan de pago<br>**When** consulta las condiciones del servicio<br>**Then** puede identificar la existencia de una modalidad freemium y sus limitaciones frente a los planes de pago.                                                                                                                                                                                                                 | EP01    |
| US04          | Acceder a la experiencia web desde cada segmento            | Como visitante, deseo acceder desde el Landing Page a la vista de la aplicación web correspondiente a mi segmento para registrarme o iniciar sesión.                                                                   | **Escenario 1: Acceso desde el call-to-action para cuidadoras**<br>**Given** un visitante del segmento de cuidadoras revisa el Landing Page<br>**When** selecciona el call-to-action dirigido a cuidadoras<br>**Then** la aplicación web presenta el registro de cuenta de cuidadora.<br><br>**Escenario 2: Acceso desde el call-to-action para familiares**<br>**Given** un visitante del segmento de familiares revisa el Landing Page<br>**When** selecciona el call-to-action dirigido a familiares<br>**Then** la aplicación web presenta el acceso para familiares con invitación.                                                                                                                                                                                                                                     | EP01    |
| US05          | Registrar una cuenta de cuidadora o enfermera               | Como cuidadora o enfermera, deseo crear una cuenta en Vitalita para gestionar de forma centralizada la información de los adultos mayores que tengo a cargo.                                                           | **Escenario 1: Registro satisfactorio**<br>**Given** una cuidadora o enfermera proporciona los datos obligatorios válidos y no existe una cuenta asociada a su identidad de acceso<br>**When** solicita crear su cuenta<br>**Then** el sistema registra la cuenta y le asigna el rol operativo de cuidadora o enfermera.<br><br>**Escenario 2: Registro de cuenta existente**<br>**Given** una cuidadora o enfermera intenta registrarse con una identidad de acceso ya asociada a una cuenta<br>**When** solicita crear una nueva cuenta<br>**Then** el sistema no crea una cuenta duplicada e informa que ya existe un registro asociado.                                                                                                                                                                                  | EP01    |
| US06          | Iniciar sesión con permisos según el rol                    | Como usuario registrado, deseo iniciar sesión en Vitalita para acceder únicamente a las operaciones permitidas para mi rol.                                                                                            | **Escenario 1: Autenticación válida**<br>**Given** un usuario registrado proporciona credenciales válidas<br>**When** solicita iniciar sesión<br>**Then** el sistema autentica al usuario y aplica los permisos correspondientes a su rol.<br><br>**Escenario 2: Autenticación inválida**<br>**Given** un usuario proporciona credenciales que no corresponden a una cuenta válida<br>**When** solicita iniciar sesión<br>**Then** el sistema rechaza el acceso y no expone información de los adultos mayores registrados.                                                                                                                                                                                                                                                                                                  | EP01    |
| US07          | Registrar un adulto mayor                                   | Como cuidadora o enfermera, deseo registrar a un adulto mayor para iniciar su seguimiento dentro de Vitalita.                                                                                                          | **Escenario 1: Registro válido de adulto mayor**<br>**Given** una cuidadora autenticada cuenta con autorización para gestionar un nuevo adulto mayor<br>**When** registra los datos básicos de cuidado requeridos<br>**Then** el sistema crea el perfil del adulto mayor y lo asocia a la cuidadora responsable.<br><br>**Escenario 2: Datos obligatorios incompletos**<br>**Given** una cuidadora intenta registrar un adulto mayor sin completar los datos obligatorios<br>**When** solicita guardar el registro<br>**Then** el sistema no crea el perfil hasta que la información requerida sea completada correctamente.                                                                                                                                                                                                 | EP02    |
| US08          | Consultar el perfil de un adulto mayor                      | Como cuidadora o enfermera, deseo consultar el perfil de un adulto mayor a mi cargo para revisar sus datos básicos y antecedentes disponibles antes de realizar el seguimiento.                                        | **Escenario 1: Consulta de paciente asociado**<br>**Given** una cuidadora tiene asociado un adulto mayor<br>**When** consulta su perfil<br>**Then** el sistema proporciona los datos básicos y la información de cuidado disponible correspondiente a ese adulto mayor.<br><br>**Escenario 2: Consulta de paciente no asociado**<br>**Given** una cuidadora intenta consultar un adulto mayor que no está asociado a su cuenta<br>**When** solicita acceder a su perfil<br>**Then** el sistema impide el acceso a la información del adulto mayor.                                                                                                                                                                                                                                                                           | EP02    |
| US09          | Actualizar los datos básicos del adulto mayor               | Como cuidadora o enfermera, deseo actualizar los datos básicos de un adulto mayor para mantener vigente la información utilizada durante su cuidado.                                                                   | **Escenario 1: Actualización válida**<br>**Given** una cuidadora gestiona un adulto mayor registrado<br>**When** modifica datos básicos con valores válidos<br>**Then** el sistema conserva los cambios y mantiene el perfil asociado al mismo adulto mayor.<br><br>**Escenario 2: Actualización con datos inválidos**<br>**Given** una cuidadora intenta actualizar el perfil con información que no cumple las validaciones requeridas<br>**When** solicita registrar los cambios<br>**Then** el sistema no reemplaza la información válida existente por datos inválidos.                                                                                                                                                                                                                                                 | EP02    |
| US10          | Gestionar múltiples adultos mayores                         | Como cuidadora o enfermera, deseo gestionar más de un adulto mayor desde mi cuenta para organizar el trabajo cuando atiendo a varios pacientes.                                                                        | **Escenario 1: Consulta de varios pacientes**<br>**Given** una cuidadora tiene más de un adulto mayor asociado y su plan permite gestionarlos<br>**When** consulta los adultos mayores a su cargo<br>**Then** el sistema permite identificar y acceder al seguimiento de cada adulto mayor de forma independiente.<br><br>**Escenario 2: Separación de información por paciente**<br>**Given** una cuidadora administra varios adultos mayores<br>**When** registra o consulta información de uno de ellos<br>**Then** el sistema mantiene los registros asociados únicamente al adulto mayor seleccionado.                                                                                                                                                                                                                  | EP02    |
| US11          | Invitar a un familiar autorizado                            | Como cuidadora o enfermera, deseo invitar a un familiar del adulto mayor para que pueda consultar su seguimiento sin depender de reportes manuales constantes.                                                         | **Escenario 1: Invitación de familiar**<br>**Given** una cuidadora gestiona un adulto mayor registrado<br>**When** asocia a un familiar autorizado con el adulto mayor<br>**Then** el sistema registra la relación y habilita al familiar para consultar el seguimiento correspondiente.<br><br>**Escenario 2: Permisos de solo lectura**<br>**Given** un familiar se encuentra asociado a un adulto mayor mediante una invitación válida<br>**When** accede a la información del seguimiento<br>**Then** el sistema permite la consulta y restringe la modificación de los registros creados por la cuidadora.                                                                                                                                                                                                              | EP02    |
| US13          | Registrar un reporte diario                                 | Como cuidadora o enfermera, deseo registrar el estado diario del adulto mayor para conservar un seguimiento ordenado de su evolución durante la jornada.                                                               | **Escenario 1: Registro del estado diario**<br>**Given** una cuidadora tiene asociado un adulto mayor<br>**When** registra observaciones, estado de ánimo y demás información diaria requerida<br>**Then** el sistema guarda el reporte con su fecha y lo vincula al historial del adulto mayor.<br><br>**Escenario 2: Consulta posterior del reporte**<br>**Given** existe un reporte diario registrado para un adulto mayor<br>**When** un usuario autorizado consulta su seguimiento<br>**Then** el sistema incluye el reporte dentro del historial correspondiente al paciente.                                                                                                                                                                                                                                          | EP03    |
| US14          | Registrar signos vitales                                    | Como cuidadora o enfermera, deseo registrar los signos vitales del adulto mayor para mantener un historial de sus controles durante el cuidado diario.                                                                 | **Escenario 1: Registro de controles válidos**<br>**Given** una cuidadora realiza controles de signos vitales a un adulto mayor<br>**When** registra valores válidos como presión arterial, saturación, frecuencia cardíaca, temperatura o glucosa según corresponda<br>**Then** el sistema conserva los valores asociados al adulto mayor y al momento del registro.<br><br>**Escenario 2: Registro con formato inválido**<br>**Given** una cuidadora intenta registrar un signo vital con un valor que no cumple el formato esperado<br>**When** solicita guardar el control<br>**Then** el sistema no incorpora el dato inválido al historial y solicita su corrección.                                                                                                                                                   | EP03    |
| US15          | Registrar la administración de medicamentos                 | Como cuidadora o enfermera, deseo registrar la administración de medicamentos para mantener control del horario y reducir el riesgo de duplicidades u olvidos.                                                         | **Escenario 1: Administración registrada**<br>**Given** un adulto mayor tiene una medicación planificada<br>**When** la cuidadora registra que una dosis fue administrada<br>**Then** el sistema conserva la administración con referencia al medicamento, al paciente y al horario correspondiente.<br><br>**Escenario 2: Prevención de duplicidad**<br>**Given** ya existe un registro de administración para la misma medicación y horario<br>**When** se intenta registrar nuevamente la misma administración<br>**Then** el sistema evita que se confirme una duplicidad sin que la situación sea identificada.                                                                                                                                                                                                         | EP03    |
| US16          | Registrar una cita médica                                   | Como cuidadora o enfermera, deseo registrar las citas médicas del adulto mayor para mantener organizadas las atenciones y consultas programadas.                                                                       | **Escenario 1: Registro de cita**<br>**Given** una cuidadora conoce los datos de una cita médica del adulto mayor<br>**When** registra la fecha, el tipo o especialidad y la información disponible de la cita<br>**Then** el sistema incorpora la cita al seguimiento del adulto mayor.<br><br>**Escenario 2: Consulta de cita registrada**<br>**Given** una cita médica se encuentra registrada para un adulto mayor<br>**When** un usuario autorizado consulta su seguimiento<br>**Then** el sistema proporciona la información vigente de la cita asociada al paciente.                                                                                                                                                                                                                                                  | EP03    |
| US17          | Registrar el resultado de una cita médica                   | Como cuidadora o enfermera, deseo registrar el resultado y las observaciones posteriores a una cita para conservar las indicaciones relevantes dentro del historial del adulto mayor.                                  | **Escenario 1: Registro posterior a la consulta**<br>**Given** existe una cita médica registrada y la atención ya fue realizada<br>**When** la cuidadora registra el resultado y las observaciones disponibles<br>**Then** el sistema vincula la información a la cita y al historial médico del adulto mayor.<br><br>**Escenario 2: Consulta de resultado**<br>**Given** una cita contiene resultado y observaciones registradas<br>**When** un usuario autorizado consulta el historial del adulto mayor<br>**Then** el sistema presenta la información asociada a esa atención sin modificar el registro original.                                                                                                                                                                                                        | EP03    |
| US18          | Registrar un examen médico                                  | Como cuidadora o enfermera, deseo registrar los exámenes del adulto mayor para mantener organizadas sus solicitudes, resultados y antecedentes.                                                                        | **Escenario 1: Registro de examen**<br>**Given** una cuidadora dispone de información sobre un examen indicado o realizado<br>**When** registra los datos disponibles del examen<br>**Then** el sistema incorpora el examen al historial del adulto mayor.<br><br>**Escenario 2: Seguimiento de resultado pendiente**<br>**Given** un examen se encuentra registrado sin resultado disponible<br>**When** la cuidadora consulta el seguimiento<br>**Then** el sistema mantiene el examen identificado como pendiente hasta que se registre su resultado.                                                                                                                                                                                                                                                                     | EP03    |
| US19          | Adjuntar evidencia fotográfica de un examen                 | Como cuidadora o enfermera, deseo adjuntar evidencia fotográfica a un examen para conservar el respaldo del resultado junto con el registro correspondiente.                                                           | **Escenario 1: Adjunto de evidencia**<br>**Given** existe un examen registrado para un adulto mayor<br>**When** la cuidadora adjunta una evidencia fotográfica válida<br>**Then** el sistema vincula la evidencia al examen y la mantiene asociada al mismo paciente.<br><br>**Escenario 2: Registro sin evidencia inmediata**<br>**Given** la cuidadora registra un examen y todavía no dispone de evidencia fotográfica<br>**When** guarda la información del examen<br>**Then** el sistema permite conservar el examen y adjuntar la evidencia posteriormente.                                                                                                                                                                                                                                                            | EP03    |
| US20          | Registrar terapias y actividades de cuidado                 | Como cuidadora o enfermera, deseo registrar terapias y actividades de cuidado para mantener trazabilidad de las acciones realizadas durante la atención diaria.                                                        | **Escenario 1: Registro de actividad de cuidado**<br>**Given** un adulto mayor tiene una terapia o actividad de cuidado realizada<br>**When** la cuidadora registra la actividad y la fecha correspondiente<br>**Then** el sistema incorpora la actividad al seguimiento del adulto mayor.<br><br>**Escenario 2: Consulta de actividades previas**<br>**Given** existen terapias o actividades registradas para un adulto mayor<br>**When** un usuario autorizado consulta su historial<br>**Then** el sistema permite conocer las actividades registradas y su relación con el paciente.                                                                                                                                                                                                                                    | EP03    |
| US22          | Consultar el panel familiar de solo lectura                 | Como familiar autorizado, deseo consultar el seguimiento del adulto mayor para mantenerme informado sin depender de llamadas o mensajes constantes a la cuidadora.                                                     | **Escenario 1: Consulta de seguimiento autorizado**<br>**Given** un familiar está asociado a un adulto mayor<br>**When** consulta su seguimiento<br>**Then** el sistema proporciona la información disponible sobre reportes recientes, citas, exámenes y demás registros autorizados.<br><br>**Escenario 2: Restricción de modificación**<br>**Given** un familiar consulta la información de un adulto mayor asociado<br>**When** intenta modificar un registro creado por la cuidadora<br>**Then** el sistema impide la modificación porque el acceso del familiar es de solo lectura.                                                                                                                                                                                                                                    | EP04    |
| US23          | Consultar el historial centralizado del adulto mayor        | Como familiar autorizado, deseo consultar un historial centralizado para localizar rápidamente la información médica y de seguimiento que actualmente puede quedar dispersa entre mensajes, fotos o registros físicos. | **Escenario 1: Consulta de historial consolidado**<br>**Given** un familiar está autorizado a consultar a un adulto mayor<br>**When** solicita revisar su historial<br>**Then** el sistema reúne los registros de seguimiento disponibles correspondientes únicamente a ese adulto mayor.<br><br>**Escenario 2: Localización de información previa**<br>**Given** existen citas, exámenes, resultados o reportes previamente registrados<br>**When** el familiar consulta el historial del adulto mayor<br>**Then** el sistema permite recuperar esos antecedentes sin depender de mensajes enviados por la cuidadora.                                                                                                                                                                                                       | EP04    |
| US24          | Recibir notificaciones ante actualizaciones relevantes      | Como familiar autorizado, deseo recibir notificaciones sobre cambios relevantes en el seguimiento para conocer oportunamente situaciones que requieran mi atención.                                                    | **Escenario 1: Generación de notificación relevante**<br>**Given** una cuidadora registra una actualización clasificada como relevante para un adulto mayor<br>**When** el sistema procesa el nuevo registro<br>**Then** se genera una notificación para los familiares autorizados asociados al adulto mayor.<br><br>**Escenario 2: Protección de destinatarios**<br>**Given** una persona no está asociada al adulto mayor<br>**When** se genera una notificación sobre su seguimiento<br>**Then** el sistema no dirige la notificación a esa persona.                                                                                                                                                                                                                                                                     | EP04    |
| US25          | Recibir recordatorios automáticos de actividades pendientes | Como cuidadora o enfermera, deseo recibir recordatorios sobre citas, terapias y actividades pendientes para reducir el riesgo de olvidos durante el cuidado del adulto mayor.                                          | **Escenario 1: Recordatorio de actividad próxima**<br>**Given** existe una cita, terapia o actividad pendiente con fecha programada<br>**When** se aproxima el momento correspondiente según la regla de anticipación definida<br>**Then** el sistema genera un recordatorio asociado al adulto mayor y a la actividad pendiente.<br><br>**Escenario 2: Actividad completada**<br>**Given** una actividad pendiente ya fue registrada como realizada<br>**When** el sistema evalúa los recordatorios asociados<br>**Then** no genera un nuevo recordatorio para esa actividad.<br><br>**Escenario 3: Recordatorio revisado**<br>**Given** una cuidadora tiene un recordatorio pendiente<br>**When** lo marca como revisado<br>**Then** el recordatorio deja de figurar entre los pendientes y conserva la fecha de revisión. | EP04    |
| US26          | Consultar el resumen de emergencia                          | Como cuidadora o familiar autorizado, deseo consultar un resumen de emergencia del adulto mayor para disponer de su información clínica relevante al acudir a una clínica u hospital.                                  | **Escenario 1: Consulta del resumen**<br>**Given** un usuario autorizado gestiona o consulta a un adulto mayor<br>**When** solicita su resumen de emergencia<br>**Then** el sistema presenta sus datos personales, alergias, enfermedades crónicas, medicación vigente, últimos signos vitales y exámenes recientes.<br><br>**Escenario 2: Correspondencia del paciente**<br>**Given** un usuario autorizado gestiona o consulta a más de un adulto mayor<br>**When** solicita el resumen de uno de ellos<br>**Then** el resumen contiene únicamente la información del adulto mayor seleccionado.                                                                                                                                                                                                                           | EP04    |
| US28          | Seleccionar un plan de suscripción                          | Como cuidadora o enfermera, deseo seleccionar el plan de Vitalita que se ajuste a mi forma de trabajo para acceder a las capacidades correspondientes a mi nivel de uso.                                               | **Escenario 1: Selección de plan disponible**<br>**Given** una cuidadora dispone de una cuenta y consulta los planes vigentes<br>**When** selecciona un plan disponible<br>**Then** el sistema registra la selección y aplica las condiciones correspondientes una vez cumplidos los requisitos de activación.<br><br>**Escenario 2: Respeto de límites del plan**<br>**Given** una cuidadora utiliza un plan con límites definidos, como la cantidad de adultos mayores gestionables<br>**When** intenta realizar una operación que excede esos límites<br>**Then** el sistema mantiene las restricciones correspondientes al plan actual.                                                                                                                                                                                  | EP05    |
| US29          | Pagar la suscripción mediante la pasarela                   | Como cuidadora o enfermera, deseo pagar mi suscripción mediante la pasarela de pagos para activar o mantener el plan contratado.                                                                                       | **Escenario 1: Pago confirmado**<br>**Given** una cuidadora selecciona un plan de pago<br>**When** la pasarela confirma la transacción<br>**Then** el sistema registra el pago y activa la suscripción del plan contratado.<br><br>**Escenario 2: Pago no confirmado**<br>**Given** una cuidadora inicia el pago de una suscripción<br>**When** la transacción es rechazada o cancelada<br>**Then** el sistema no activa la suscripción e informa que el pago no fue completado.                                                                                                                                                                                                                                                                                                                                             | EP05    |
| US31          | Crear cuenta de familiar mediante invitación                | Como familiar invitado, deseo crear mi cuenta a partir de la invitación recibida para consultar el seguimiento del adulto mayor.                                                                                       | **Escenario 1: Invitación vigente**<br>**Given** un familiar recibió una invitación vigente<br>**When** registra sus datos obligatorios desde la invitación<br>**Then** el sistema crea su cuenta con rol de familiar y lo asocia al adulto mayor en modalidad de solo lectura.<br><br>**Escenario 2: Invitación vencida o revocada**<br>**Given** un familiar intenta usar una invitación vencida o revocada<br>**When** solicita crear su cuenta<br>**Then** el sistema no crea la cuenta e informa que la invitación no es válida.                                                                                                                                                                                                                                                                                        | EP01    |
| US32          | Gestionar los familiares autorizados                        | Como cuidadora o enfermera, deseo consultar y revocar los accesos de los familiares para controlar quién ve la información del adulto mayor.                                                                           | **Escenario 1: Consulta de familiares**<br>**Given** una cuidadora gestiona un adulto mayor con familiares autorizados<br>**When** consulta los familiares asociados<br>**Then** el sistema presenta cada familiar con su parentesco y el estado de su acceso.<br><br>**Escenario 2: Revocación de acceso**<br>**Given** un familiar tiene acceso activo a un adulto mayor<br>**When** la cuidadora revoca ese acceso<br>**Then** el familiar deja de consultar la información del adulto mayor.                                                                                                                                                                                                                                                                                                                             | EP02    |
| US33          | Consultar el calendario de actividades                      | Como cuidadora o enfermera, deseo consultar en un calendario las citas, terapias y recordatorios para organizar la jornada del adulto mayor.                                                                           | **Escenario 1: Consulta mensual**<br>**Given** un adulto mayor tiene citas, terapias o recordatorios programados<br>**When** la cuidadora consulta el calendario de un mes<br>**Then** el sistema presenta las actividades ordenadas por fecha e identificadas por tipo.<br><br>**Escenario 2: Día sin actividades**<br>**Given** un día no tiene actividades programadas<br>**When** la cuidadora consulta ese día<br>**Then** el sistema indica que no existen actividades registradas.                                                                                                                                                                                                                                                                                                                                    | EP04    |
| US34          | Crear un recordatorio personalizado                         | Como cuidadora o enfermera, deseo crear recordatorios propios para no olvidar actividades que no provienen de una cita o examen.                                                                                       | **Escenario 1: Recordatorio válido**<br>**Given** una cuidadora gestiona un adulto mayor<br>**When** registra un recordatorio con mensaje y fecha futura<br>**Then** el sistema programa el recordatorio como pendiente.<br><br>**Escenario 2: Fecha pasada**<br>**Given** una cuidadora registra un recordatorio con fecha pasada<br>**When** solicita guardarlo<br>**Then** el sistema no programa el recordatorio e informa que la fecha no es válida.                                                                                                                                                                                                                                                                                                                                                                    | EP04    |
| US35          | Actualizar mi perfil profesional                            | Como cuidadora o enfermera, deseo mantener actualizado mi perfil profesional para que los familiares conozcan quién cuida al adulto mayor.                                                                             | **Escenario 1: Actualización válida**<br>**Given** una cuidadora autenticada<br>**When** actualiza su título profesional, teléfono o certificaciones con datos válidos<br>**Then** el sistema conserva los cambios en su perfil.<br><br>**Escenario 2: Datos incompletos**<br>**Given** una cuidadora deja vacío un dato obligatorio de su perfil<br>**When** solicita guardar los cambios<br>**Then** el sistema no reemplaza la información vigente y solicita completar el dato.                                                                                                                                                                                                                                                                                                                                          | EP02    |
| US36          | Filtrar el historial del adulto mayor                       | Como familiar autorizado, deseo filtrar el historial por tipo, fecha o palabra clave para encontrar rápidamente un registro específico.                                                                                | **Escenario 1: Filtro con resultados**<br>**Given** el historial contiene registros de distintos tipos<br>**When** el familiar aplica un filtro de tipo y rango de fechas<br>**Then** el sistema presenta solo los registros que cumplen ambos criterios.<br><br>**Escenario 2: Filtro sin resultados**<br>**Given** ningún registro cumple el filtro aplicado<br>**When** el familiar consulta el historial<br>**Then** el sistema indica que no se encontraron registros.                                                                                                                                                                                                                                                                                                                                                  | EP04    |
| US37          | Exportar el resumen de emergencia en PDF                    | Como cuidadora o familiar autorizado, deseo exportar el resumen de emergencia en PDF para presentarlo en una clínica sin depender de la conexión a internet.                                                           | **Escenario 1: Exportación**<br>**Given** existe un resumen de emergencia del adulto mayor<br>**When** el usuario solicita exportarlo<br>**Then** el sistema genera un PDF con datos del paciente, alergias, medicación vigente, últimos signos vitales y exámenes recientes.<br><br>**Escenario 2: Información incompleta**<br>**Given** el adulto mayor no tiene alergias o medicación registradas<br>**When** el usuario exporta el resumen<br>**Then** el documento indica "Sin registros" en esas secciones en lugar de omitirlas.                                                                                                                                                                                                                                                                                      | EP04    |
| US38          | Consultar el estado de mi suscripción y pagos               | Como cuidadora o enfermera, deseo consultar el estado de mi plan y mis pagos para saber hasta cuándo tengo acceso a las funcionalidades contratadas.                                                                   | **Escenario 1: Suscripción activa**<br>**Given** una cuidadora tiene una suscripción activa<br>**When** consulta su suscripción<br>**Then** el sistema presenta el plan, la fecha de vencimiento y los pagos realizados.<br><br>**Escenario 2: Suscripción vencida**<br>**Given** la suscripción de una cuidadora venció<br>**When** consulta su suscripción<br>**Then** el sistema indica el vencimiento y las funcionalidades restringidas.                                                                                                                                                                                                                                                                                                                                                                                | EP05    |
| US39          | Cambiar el idioma del sitio                                 | Como visitante, deseo cambiar el idioma del sitio para comprender la propuesta de Vitalita en mi idioma de preferencia.                                                                                                | **Escenario 1: Cambio de idioma**<br>**Given** un visitante navega el Landing Page en inglés<br>**When** selecciona español<br>**Then** todas las secciones, botones y enlaces del sitio se presentan en español.<br><br>**Escenario 2: Idioma por defecto**<br>**Given** un visitante accede por primera vez<br>**When** el sitio carga<br>**Then** el contenido se presenta en inglés como idioma predeterminado.                                                                                                                                                                                                                                                                                                                                                                                                          | EP01    |
| US40          | Consultar los términos y condiciones                        | Como visitante, deseo consultar los términos y condiciones y la política de privacidad para conocer cómo se usan los datos de salud antes de registrarme.                                                              | **Escenario 1: Acceso desde el footer**<br>**Given** un visitante revisa el footer del sitio<br>**When** selecciona Términos y condiciones o Política de privacidad<br>**Then** el sistema presenta el documento en el idioma activo.<br><br>**Escenario 2: Consistencia con la aplicación**<br>**Given** un usuario revisa el footer de la aplicación web<br>**When** selecciona Términos y condiciones<br>**Then** el sistema presenta el mismo documento publicado en el Landing Page.                                                                                                                                                                                                                                                                                                                                    | EP01    |

### Technical Stories

| Technical Story ID | Título                                                             | Descripción                                                                                                                                                                   | Criterios de Aceptación                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Epic ID |
| ------------------ | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| TS01               | Proveer endpoints de registro e inicio de sesión                   | Como Developer, deseo disponer de endpoints de registro e inicio de sesión para autenticar a cuidadoras y familiares desde la aplicación web.                                 | **Escenario 1: Registro válido**<br>**Given** un cliente envía un POST a `/api/v1/authentication/sign-up` con datos válidos y un correo no registrado<br>**When** la API procesa la solicitud<br>**Then** responde `201 Created` con el identificador y el rol del usuario, sin incluir la contraseña.<br><br>**Escenario 2: Credenciales inválidas**<br>**Given** un cliente envía un POST a `/api/v1/authentication/sign-in` con credenciales incorrectas<br>**When** la API procesa la solicitud<br>**Then** responde `401 Unauthorized` y no emite un token.          | EP06    |
| TS02               | Proveer endpoints de adultos mayores y perfiles                    | Como Developer, deseo disponer de endpoints para registrar, consultar y actualizar adultos mayores y perfiles para integrar su gestión con la aplicación web.                 | **Escenario 1: Registro válido**<br>**Given** una cuidadora autenticada envía un POST a `/api/v1/older-adults` con datos válidos y su plan lo permite<br>**When** la API procesa la solicitud<br>**Then** responde `201 Created` con el recurso creado.<br><br>**Escenario 2: Límite del plan alcanzado**<br>**Given** la cuidadora alcanzó el máximo de adultos mayores de su plan<br>**When** envía un POST a `/api/v1/older-adults`<br>**Then** la API responde `403 Forbidden` indicando que el plan no permite más registros.                                        | EP06    |
| TS03               | Proveer endpoints de invitación y acceso familiar                  | Como Developer, deseo disponer de endpoints para invitar, aceptar y revocar accesos familiares para integrar la colaboración con la familia.                                  | **Escenario 1: Invitación creada**<br>**Given** una cuidadora envía un POST a `/api/v1/older-adults/{id}/family-access` con un correo válido<br>**When** la API procesa la solicitud<br>**Then** responde `201 Created` con el acceso en estado pendiente y su fecha de expiración.<br><br>**Escenario 2: Invitación inválida**<br>**Given** un cliente envía un POST a `/api/v1/family-access/accept` con un código vencido o revocado<br>**When** la API procesa la solicitud<br>**Then** responde `410 Gone` sin crear el acceso.                                      | EP06    |
| TS04               | Proveer endpoints de reportes diarios, signos vitales y medicación | Como Developer, deseo disponer de endpoints para registrar y consultar reportes diarios, signos vitales y administración de medicamentos para integrar el seguimiento diario. | **Escenario 1: Signo vital válido**<br>**Given** una cuidadora envía un POST a `/api/v1/older-adults/{id}/vital-signs` con un valor dentro del formato esperado<br>**When** la API procesa la solicitud<br>**Then** responde `201 Created` con el registro y su fecha de medición.<br><br>**Escenario 2: Administración duplicada**<br>**Given** ya existe una administración para el mismo medicamento y horario<br>**When** se envía un POST repetido a `/api/v1/medications/{id}/administrations`<br>**Then** la API responde `409 Conflict` sin duplicar el registro. | EP06    |
| TS05               | Proveer endpoints de citas y exámenes                              | Como Developer, deseo disponer de endpoints para registrar citas, sus resultados y exámenes para integrar el historial clínico.                                               | **Escenario 1: Cita registrada**<br>**Given** una cuidadora envía un POST a `/api/v1/older-adults/{id}/appointments` con fecha y especialidad<br>**When** la API procesa la solicitud<br>**Then** responde `201 Created` y publica el evento que programa el recordatorio.<br><br>**Escenario 2: Adulto mayor no asociado**<br>**Given** una cuidadora envía una solicitud sobre un adulto mayor que no está a su cargo<br>**When** la API procesa la solicitud<br>**Then** responde `403 Forbidden` sin exponer información.                                             | EP06    |
| TS06               | Proveer endpoints de evidencias y resumen de emergencia            | Como Developer, deseo disponer de endpoints para adjuntar evidencias y obtener el resumen de emergencia para integrar la gestión de archivos clínicos.                        | **Escenario 1: Evidencia adjuntada**<br>**Given** una cuidadora envía un POST a `/api/v1/exams/{id}/evidences` con una imagen válida<br>**When** la API procesa la solicitud<br>**Then** responde `201 Created` con la URL del archivo almacenado.<br><br>**Escenario 2: Formato no permitido**<br>**Given** un cliente envía un archivo con un tipo no admitido<br>**When** la API procesa la solicitud<br>**Then** responde `415 Unsupported Media Type` sin almacenar el archivo.                                                                                      | EP06    |
| TS07               | Proveer endpoints del panel e historial familiar                   | Como Developer, deseo disponer de endpoints de consulta del panel y del historial para integrar la experiencia del familiar.                                                  | **Escenario 1: Consulta autorizada**<br>**Given** un familiar con acceso activo envía un GET a `/api/v1/older-adults/{id}/history?type=exam&from=2026-09-01`<br>**When** la API procesa la solicitud<br>**Then** responde `200 OK` con los registros filtrados.<br><br>**Escenario 2: Acceso no autorizado**<br>**Given** un familiar sin acceso activo solicita el historial de un adulto mayor<br>**When** la API procesa la solicitud<br>**Then** responde `403 Forbidden` sin devolver información.                                                                   | EP06    |
| TS08               | Proveer endpoints de recordatorios, notificaciones y calendario    | Como Developer, deseo disponer de endpoints de recordatorios, notificaciones y calendario para integrar la planificación del cuidado.                                         | **Escenario 1: Recordatorio revisado**<br>**Given** una cuidadora envía un PATCH a `/api/v1/reminders/{id}` con estado revisado<br>**When** la API procesa la solicitud<br>**Then** responde `200 OK` con la fecha de revisión.<br><br>**Escenario 2: Fecha inválida**<br>**Given** un cliente envía un POST a `/api/v1/reminders` con una fecha pasada<br>**When** la API procesa la solicitud<br>**Then** responde `400 Bad Request` con el detalle de la validación.                                                                                                   | EP06    |
| TS09               | Proveer endpoints de planes y suscripciones                        | Como Developer, deseo disponer de endpoints de planes y suscripciones para integrar el modelo de monetización.                                                                | **Escenario 1: Consulta de planes**<br>**Given** un cliente envía un GET a `/api/v1/plans`<br>**When** la API procesa la solicitud<br>**Then** responde `200 OK` con los planes activos, sus precios y límites.<br><br>**Escenario 2: Plan inexistente**<br>**Given** una cuidadora envía un POST a `/api/v1/subscriptions` con un plan inexistente<br>**When** la API procesa la solicitud<br>**Then** responde `404 Not Found` sin crear la suscripción.                                                                                                                | EP06    |
| TS10               | Proveer endpoints de pagos con la pasarela                         | Como Developer, deseo disponer de endpoints de pago con la pasarela para activar suscripciones.                                                                               | **Escenario 1: Pago aprobado**<br>**Given** una cuidadora con una suscripción pendiente envía un POST a `/api/v1/payments` con el token generado por Culqi<br>**When** la API realiza el cobro en Culqi con el monto del plan<br>**Then** responde `201 Created` con el pago aprobado y activa la suscripción.<br><br>**Escenario 2: Pago rechazado**<br>**Given** la pasarela rechaza el cobro<br>**When** la API procesa la respuesta<br>**Then** responde `402 Payment Required` con el mensaje de la pasarela, registra el pago rechazado y mantiene el plan vigente. | EP06    |

## 3.2. Impact Mapping

![Impact Mapping](assets/images/diagrams/impact-map.png)

## 3.3. Product Backlog

| Orden | User Story ID | Título                                                             | Descripción                                                                                                                                                                                                            | Story Points |
| ----- | ------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: |
| 1     | US01          | Conocer la propuesta de valor de Vitalita                          | Como visitante, deseo conocer el propósito y los beneficios de Vitalita para determinar si la solución responde a mis necesidades de seguimiento del cuidado de un adulto mayor.                                       |            3 |
| 2     | US02          | Consultar las funcionalidades principales                          | Como visitante, deseo conocer las funcionalidades principales de Vitalita para comprender qué actividades de cuidado y seguimiento puede apoyar la plataforma.                                                         |            3 |
| 3     | US03          | Consultar los planes del servicio                                  | Como visitante, deseo conocer los planes de Vitalita para evaluar las condiciones de acceso antes de registrarme o contratar una suscripción.                                                                          |            2 |
| 4     | US04          | Acceder a la experiencia web desde cada segmento                   | Como visitante, deseo acceder desde el Landing Page a la vista de la aplicación web correspondiente a mi segmento para registrarme o iniciar sesión.                                                                   |            2 |
| 5     | US39          | Cambiar el idioma del sitio                                        | Como visitante, deseo cambiar el idioma del sitio para comprender la propuesta de Vitalita en mi idioma de preferencia.                                                                                                |            1 |
| 6     | US40          | Consultar los términos y condiciones                               | Como visitante, deseo consultar los términos y condiciones y la política de privacidad para conocer cómo se usan los datos de salud antes de registrarme.                                                              |            1 |
| 7     | US07          | Registrar un adulto mayor                                          | Como cuidadora o enfermera, deseo registrar a un adulto mayor para iniciar su seguimiento dentro de Vitalita.                                                                                                          |            5 |
| 8     | US13          | Registrar un reporte diario                                        | Como cuidadora o enfermera, deseo registrar el estado diario del adulto mayor para conservar un seguimiento ordenado de su evolución durante la jornada.                                                               |            3 |
| 9     | US14          | Registrar signos vitales                                           | Como cuidadora o enfermera, deseo registrar los signos vitales del adulto mayor para mantener un historial de sus controles durante el cuidado diario.                                                                 |            3 |
| 10    | US15          | Registrar la administración de medicamentos                        | Como cuidadora o enfermera, deseo registrar la administración de medicamentos para mantener control del horario y reducir el riesgo de duplicidades u olvidos.                                                         |            5 |
| 11    | US16          | Registrar una cita médica                                          | Como cuidadora o enfermera, deseo registrar las citas médicas del adulto mayor para mantener organizadas las atenciones y consultas programadas.                                                                       |            3 |
| 12    | US17          | Registrar el resultado de una cita médica                          | Como cuidadora o enfermera, deseo registrar el resultado y las observaciones posteriores a una cita para conservar las indicaciones relevantes dentro del historial del adulto mayor.                                  |            3 |
| 13    | US18          | Registrar un examen médico                                         | Como cuidadora o enfermera, deseo registrar los exámenes del adulto mayor para mantener organizadas sus solicitudes, resultados y antecedentes.                                                                        |            3 |
| 14    | US19          | Adjuntar evidencia fotográfica de un examen                        | Como cuidadora o enfermera, deseo adjuntar evidencia fotográfica a un examen para conservar el respaldo del resultado junto con el registro correspondiente.                                                           |            5 |
| 15    | US11          | Invitar a un familiar autorizado                                   | Como cuidadora o enfermera, deseo invitar a un familiar del adulto mayor para que pueda consultar su seguimiento sin depender de reportes manuales constantes.                                                         |            5 |
| 16    | US31          | Crear cuenta de familiar mediante invitación                       | Como familiar invitado, deseo crear mi cuenta a partir de la invitación recibida para consultar el seguimiento del adulto mayor.                                                                                       |            3 |
| 17    | US22          | Consultar el panel familiar de solo lectura                        | Como familiar autorizado, deseo consultar el seguimiento del adulto mayor para mantenerme informado sin depender de llamadas o mensajes constantes a la cuidadora.                                                     |            5 |
| 18    | US23          | Consultar el historial centralizado del adulto mayor               | Como familiar autorizado, deseo consultar un historial centralizado para localizar rápidamente la información médica y de seguimiento que actualmente puede quedar dispersa entre mensajes, fotos o registros físicos. |            5 |
| 19    | US26          | Consultar el resumen de emergencia                                 | Como cuidadora o familiar autorizado, deseo consultar un resumen de emergencia del adulto mayor para disponer de su información clínica relevante al acudir a una clínica u hospital.                                  |            3 |
| 20    | US37          | Exportar el resumen de emergencia en PDF                           | Como cuidadora o familiar autorizado, deseo exportar el resumen de emergencia en PDF para presentarlo en una clínica sin depender de la conexión a internet.                                                           |            3 |
| 21    | US33          | Consultar el calendario de actividades                             | Como cuidadora o enfermera, deseo consultar en un calendario las citas, terapias y recordatorios para organizar la jornada del adulto mayor.                                                                           |            3 |
| 22    | US25          | Recibir recordatorios automáticos de actividades pendientes        | Como cuidadora o enfermera, deseo recibir recordatorios sobre citas, terapias y actividades pendientes para reducir el riesgo de olvidos durante el cuidado del adulto mayor.                                          |            5 |
| 23    | US34          | Crear un recordatorio personalizado                                | Como cuidadora o enfermera, deseo crear recordatorios propios para no olvidar actividades que no provienen de una cita o examen.                                                                                       |            2 |
| 24    | US24          | Recibir notificaciones ante actualizaciones relevantes             | Como familiar autorizado, deseo recibir notificaciones sobre cambios relevantes en el seguimiento para conocer oportunamente situaciones que requieran mi atención.                                                    |            5 |
| 25    | US20          | Registrar terapias y actividades de cuidado                        | Como cuidadora o enfermera, deseo registrar terapias y actividades de cuidado para mantener trazabilidad de las acciones realizadas durante la atención diaria.                                                        |            3 |
| 26    | US36          | Filtrar el historial del adulto mayor                              | Como familiar autorizado, deseo filtrar el historial por tipo, fecha o palabra clave para encontrar rápidamente un registro específico.                                                                                |            3 |
| 27    | US08          | Consultar el perfil de un adulto mayor                             | Como cuidadora o enfermera, deseo consultar el perfil de un adulto mayor a mi cargo para revisar sus datos básicos y antecedentes disponibles antes de realizar el seguimiento.                                        |            2 |
| 28    | US09          | Actualizar los datos básicos del adulto mayor                      | Como cuidadora o enfermera, deseo actualizar los datos básicos de un adulto mayor para mantener vigente la información utilizada durante su cuidado.                                                                   |            3 |
| 29    | US32          | Gestionar los familiares autorizados                               | Como cuidadora o enfermera, deseo consultar y revocar los accesos de los familiares para controlar quién ve la información del adulto mayor.                                                                           |            3 |
| 30    | US35          | Actualizar mi perfil profesional                                   | Como cuidadora o enfermera, deseo mantener actualizado mi perfil profesional para que los familiares conozcan quién cuida al adulto mayor.                                                                             |            2 |
| 31    | US10          | Gestionar múltiples adultos mayores                                | Como cuidadora o enfermera, deseo gestionar más de un adulto mayor desde mi cuenta para organizar el trabajo cuando atiendo a varios pacientes.                                                                        |            5 |
| 32    | US28          | Seleccionar un plan de suscripción                                 | Como cuidadora o enfermera, deseo seleccionar el plan de Vitalita que se ajuste a mi forma de trabajo para acceder a las capacidades correspondientes a mi nivel de uso.                                               |            3 |
| 33    | US29          | Pagar la suscripción mediante la pasarela                          | Como cuidadora o enfermera, deseo pagar mi suscripción mediante la pasarela de pagos para activar o mantener el plan contratado.                                                                                       |            5 |
| 34    | US38          | Consultar el estado de mi suscripción y pagos                      | Como cuidadora o enfermera, deseo consultar el estado de mi plan y mis pagos para saber hasta cuándo tengo acceso a las funcionalidades contratadas.                                                                   |            3 |
| 35    | US05          | Registrar una cuenta de cuidadora o enfermera                      | Como cuidadora o enfermera, deseo crear una cuenta en Vitalita para gestionar de forma centralizada la información de los adultos mayores que tengo a cargo.                                                           |            5 |
| 36    | US06          | Iniciar sesión con permisos según el rol                           | Como usuario registrado, deseo iniciar sesión en Vitalita para acceder únicamente a las operaciones permitidas para mi rol.                                                                                            |            5 |
| 37    | TS01          | Proveer endpoints de registro e inicio de sesión                   | Como Developer, deseo disponer de endpoints de registro e inicio de sesión para autenticar a cuidadoras y familiares desde la aplicación web.                                                                          |            5 |
| 38    | TS02          | Proveer endpoints de adultos mayores y perfiles                    | Como Developer, deseo disponer de endpoints para registrar, consultar y actualizar adultos mayores y perfiles para integrar su gestión con la aplicación web.                                                          |            5 |
| 39    | TS03          | Proveer endpoints de invitación y acceso familiar                  | Como Developer, deseo disponer de endpoints para invitar, aceptar y revocar accesos familiares para integrar la colaboración con la familia.                                                                           |            3 |
| 40    | TS04          | Proveer endpoints de reportes diarios, signos vitales y medicación | Como Developer, deseo disponer de endpoints para registrar y consultar reportes diarios, signos vitales y administración de medicamentos para integrar el seguimiento diario.                                          |            5 |
| 41    | TS05          | Proveer endpoints de citas y exámenes                              | Como Developer, deseo disponer de endpoints para registrar citas, sus resultados y exámenes para integrar el historial clínico.                                                                                        |            5 |
| 42    | TS06          | Proveer endpoints de evidencias y resumen de emergencia            | Como Developer, deseo disponer de endpoints para adjuntar evidencias y obtener el resumen de emergencia para integrar la gestión de archivos clínicos.                                                                 |            5 |
| 43    | TS07          | Proveer endpoints del panel e historial familiar                   | Como Developer, deseo disponer de endpoints de consulta del panel y del historial para integrar la experiencia del familiar.                                                                                           |            3 |
| 44    | TS08          | Proveer endpoints de recordatorios, notificaciones y calendario    | Como Developer, deseo disponer de endpoints de recordatorios, notificaciones y calendario para integrar la planificación del cuidado.                                                                                  |            5 |
| 45    | TS09          | Proveer endpoints de planes y suscripciones                        | Como Developer, deseo disponer de endpoints de planes y suscripciones para integrar el modelo de monetización.                                                                                                         |            3 |
| 46    | TS10          | Proveer endpoints de pagos con la pasarela                         | Como Developer, deseo disponer de endpoints de pago con la pasarela para activar suscripciones.                                                                                                                        |            5 |

# Capítulo IV: Product Design

## 4.1. Style Guidelines.

Un Style Guideline es un conjunto de criterios y lineamientos que permiten mantener uniformidad en la redacción, el diseño y la presentación de documentos, contenidos digitales, proyectos de software y otros productos creativos. A continuación, se presentan las especificaciones y parámetros definidos para mantener una estructura coherente y consistente a lo largo del proyecto .

### 4.1.1. General Style Guidelines.

#### **Brand Overview**

Vitalita es una plataforma web orientada al seguimiento y organización del cuidado de adultos mayores. Su propósito es centralizar información relevante del paciente, permitiendo que el enfermero registre y consulte datos importantes, mientras que los familiares pueden visualizar el estado del adulto mayor de forma clara y ordenada.

La identidad visual de Vitalita busca transmitir cercanía, seguridad y cuidado humano, manteniendo una estética limpia y profesional relacionada con el ámbito de la salud digital.

#### **Brand Name**

El nombre Vitalita se relaciona con el concepto de “vitalidad”, haciendo referencia al bienestar, la salud y el seguimiento constante del adulto mayor. El nombre refuerza la idea de una plataforma enfocada en cuidar y monitorear aspectos importantes de la vida diaria del paciente.

#### **Typography**

La aplicación puede utilizar una tipografía sans serif moderna y legible, adecuada para

interfaces web y contenido médico.

- Inter para textos generales, botones, formularios, etiquetas y contenido informativo.

- Inter Semi Bold / Bold para títulos, encabezados y secciones principales.

Esta elección permite mantener una lectura clara, especialmente en información sensible como signos vitales, notas médicas, resultados y recordatorios.

#### **Colors**

La paleta visual de Vitalita debe estar asociada a salud, confianza y claridad.

| Color                 | Código HEX | Significado                                  |
| --------------------- | ---------- | -------------------------------------------- |
| Verde teal primario   | #0F766E    | Salud, confianza y acción principal          |
| Verde teal secundario | #14B8A6    | Apoyo visual, botones y elementos destacados |
| Verde menta claro     | #ECFDF5    | Fondo suave, bienestar y tranquilidad        |
| Azul informativo      | #E0F2FE    | Información médica y datos relevantes        |
| Naranja               | #F97316    | Alertas, recordatorios y eventos próximos    |
| Blanco                | #FFFFFF    | Limpieza visual y claridad                   |
| Gris claro            | #F8FAFC    | Fondos secundarios y separación de secciones |
| Texto principal       | #111827    | Lectura principal                            |
| Texto secundario      | #475569    | Descripciones y contenido de apoyo           |

#### **Visual Style**

El estilo visual de Vitalita se basa en:

- interfaces limpias y ordenadas;

- uso de tarjetas para separar información del paciente;

- colores suaves asociados al cuidado y salud;

- bordes redondeados para generar una sensación amigable;

- jerarquía visual clara para diferenciar datos importantes;

- paneles informativos para signos vitales, notas, exámenes y calendario;

- uso de color naranja para destacar recordatorios o alertas importantes.

### 4.1.2. Web Style Guidelines.

La aplicación web de Vitalita debe estar diseñada bajo una lógica responsive, adaptándose correctamente a escritorio, tablet y dispositivos móviles. La estructura visual debe permitir que el enfermero/cuidador y el familiar encuentren rápidamente la información del paciente.

La interfaz principal considera:

- un menú tipo sandwich con las opciones principales;

- una vista Home con el perfil del paciente;

- visualización de signos vitales como ritmo cardíaco, temperatura y otros datos de salud;

- sección de notas del paciente;

- sección de exámenes médicos y resultados;

- calendario general;

- sección de familiares;

- panel derecho con notificaciones y recordatorios;

- perfil profesional del enfermero/cuidador.

El diseño debe mantener una navegación simple, evitando saturar la pantalla con demasiada información. Debido a que se trata de una aplicación relacionada con salud, la legibilidad y la claridad son más importantes que la decoración visual excesiva.

El enfermero/cuidador puede registrar y gestionar información del paciente, mientras que el familiar tiene una experiencia principalmente de consulta. Por ello, la interfaz debe diferenciar claramente entre acciones editables y contenido solo visualizable.

## 4.2. Information Architecture.

La **Information Architecture** de Vitalita organiza los contenidos y funcionalidades de la aplicación para que cada usuario pueda acceder de manera rápida y comprensible a la información que necesita.

La arquitectura de información se basa en dos perfiles principales:

- **Enfermero/cuidador** : usuario operativo que registra, consulta y organiza información del paciente.

- **Familiar** : usuario de consulta que visualiza la información del adulto mayor, pero no puede modificar datos críticos como el calendario o los recordatorios.

El adulto mayor es el centro de la información, pero no actúa como usuario activo dentro del sistema.

### 4.2.1. Organization Systems.

Vitalita utiliza una organización jerárquica combinada con organización por tareas y roles.

#### **Organización por rol**

#### **Enfermero/cuidador:**

La cuidadora trabaja con un adulto mayor activo a la vez. Cuando su plan le permite gestionar más de uno, cambia de paciente desde un selector ubicado en la barra superior, y toda la información mostrada corresponde únicamente al adulto mayor seleccionado. Desde la plataforma puede visualizar el perfil del paciente, registrar notas, guardar exámenes o resultados, gestionar el calendario y revisar los familiares asociados.

#### **Familiar:**

El familiar puede visualizar la información del paciente, revisar notas, consultar exámenes y resultados, observar el calendario y ver el perfil profesional del enfermero. Sin embargo, no puede editar el calendario ni agregar recordatorios.

#### **Organización de la aplicación web**

Las secciones principales son:

- **Home** : muestra el perfil del paciente y sus signos de salud.

- **Notas del paciente:** contiene sucesos, medicamentos tomados y observaciones.

- **Exámenes médicos y resultados:** almacena tomografías, exámenes, análisis y resultados médicos.

- **Calendario general:** muestra citas médicas, asistencias y recordatorios.

- **Familiares:** permite visualizar los familiares asociados al paciente.

- **Perfil del enfermero:** muestra nombre, foto, correo, estudios, certificaciones y titulaciones.

### 4.2.2. Labeling Systems.

Los sistemas de etiquetado de Vitalita buscan que la interfaz sea clara, comprensible y fácil de usar para usuarios no técnicos.

#### **1. Etiquetas textuales**

Las etiquetas principales deben ser simples y directas:

- “Home”

- “Notas del paciente”

- “Exámenes médicos y resultados”

- “Calendario general”

- “Familiares”

- “Perfil del enfermero”

- “Agregar recordatorio”

- “Ver resultado”

- “Registrar nota”

#### **2. Etiquetas de encabezado**

Ejemplos de encabezados dentro del sistema:

- Perfil del paciente

- Signos de salud

- Notas recientes

- Exámenes médicos

- Calendario de citas

- Familiares asociados

- Perfil profesional del enfermero

#### **3. Etiquetas icónicas**

Se pueden utilizar íconos relacionados con:

- casa para Home;

- nota o documento para notas del paciente;

- carpeta médica para exámenes y resultados;

- calendario para citas y recordatorios;

- grupo de personas para familiares;

- campana para notificaciones;

- usuario profesional para perfil del enfermero.

#### **4. Tooltips**

Ejemplos de mensajes de ayuda:

- “Información general del paciente”

- “Última nota registrada”

- “Resultado médico almacenado”

- “Cita médica próxima”

- “Solo disponible para visualización”

- “El familiar no puede editar este calendario”

### 4.2.3. SEO Tags and Meta Tags.

| **Etiqueta**  | **Contenido**                                                                                                                                         |
| ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `title`       | Vitalita - Seguimiento digital para el cuidado de adultos mayores                                                                                     |
| `description` | Plataforma web para enfermeros, cuidadores y familiares que centraliza signos de salud, notas, exámenes, calendario y recordatorios del adulto mayor. |
| `keywords`    | cuidado de adultos mayores, enfermero, cuidador, seguimiento médico, signos vitales, familiares, recordatorios médicos, historial clínico             |
| `viewport`    | width=device-width, initial-scale=1.0                                                                                                                 |
| `author`      | Vitalita                                                                                                                                              |
| `copyright`   | © 2026 Vitalita                                                                                                                                       |

### 4.2.4. Searching Systems.

El sistema de búsqueda de Vitalita debe permitir localizar información relevante del paciente de manera rápida y ordenada.

#### **Búsqueda por categoría**

Permite filtrar información según el tipo de contenido:

- notas del paciente;

- exámenes médicos;

- resultados;

- citas médicas;

- familiares;

- recordatorios.

#### **Búsqueda por fecha**

Permite ubicar registros según una fecha específica, especialmente en:

- notas diarias;

- citas médicas;

- asistencias médicas;

- resultados almacenados;

- recordatorios.

#### **Búsqueda por palabra clave**

Permite encontrar información usando términos específicos como:

- nombre de medicamento;

- tipo de examen;

- síntoma;

- observación registrada;

- nombre de familiar;

- cita médica.

Como la cuidadora trabaja con un adulto mayor activo a la vez, las búsquedas se ejecutan siempre dentro del paciente seleccionado. El selector de pacientes solo aparece cuando el plan contratado permite gestionar más de uno.

### 4.2.5. Navigation Systems.

Vitalita cuenta con un sistema de navegación basado en un **menú tipo sandwich** , diseñado para facilitar el acceso a las secciones principales de la plataforma.

Las opciones del menú son:

1. **Home**

2. **Notas del paciente**

3. **Exámenes médicos y resultados**

4. **Calendario general**

5. **Familiares**

Además, la aplicación cuenta con un panel derecho donde se muestran notificaciones y recordatorios importantes.

#### **Navegación del enfermero/cuidador**

El flujo principal del enfermero es:

**Inicio de sesión → Home → Notas del paciente → Exámenes médicos y resultados → Calendario general → Familiares**

El enfermero puede registrar notas, guardar exámenes, agregar citas médicas y crear recordatorios. Si su plan lo permite, puede registrar adultos mayores adicionales y alternar entre ellos desde el selector de pacientes.

#### **Navegación del familiar**

El flujo principal del familiar es:

**Inicio de sesión → Home → Notas del paciente → Exámenes médicos y resultados → Calendario general → Familiares → Perfil del enfermero**

El familiar puede visualizar la información del paciente, consultar notas, revisar exámenes y observar el calendario. Sin embargo, no puede editar el calendario ni agregar recordatorios.

En conclusión, el sistema de navegación de Vitalita está diseñado para diferenciar claramente entre el rol operativo del enfermero y el rol consultivo del familiar, permitiendo una experiencia ordenada, segura y fácil de comprender.

## 4.3 Landing Page UI Design

Esta propuesta de Interfaz de Usuario (UI) para la Landing Page de Vitalita traduce las decisiones estratégicas de negocio y usabilidad en un entorno visual cohesivo, accesible y orientado a la conversión. La arquitectura de información se estructura de forma jerárquica y secuencial para guiarnos progresivamente desde la propuesta de valor principal hasta los puntos de conversión y soporte legal.

El diseño visual adopta la paleta definida en los Style Guidelines, con el verde teal #0F766E como color primario y el verde menta #ECFDF5 como fondo, asegurando una experiencia consistente entre el Landing Page y la Web Application.

### 4.3.1 Landing Page Wireframe

En la etapa de wireframing (diseño de baja/media fidelidad) para _Desktop Web Browser_ y _Mobile Web Browser_ , se establecieron las bases estructurales y de comportamiento del sitio:

- **Principios de Diseño y Arquitectura de Información:** Se definió un sistema de cuadrícula ( _grid system_ ) flexible de 12 columnas en Desktop y 4 columnas en Mobile. La navegación superior ( _Navbar_ ) organiza los bloques temáticos de manera jerárquica con enlaces ancla ( _anchor links_ ), permitiendo una exploración fluida. La distribución de bloques prioriza una narrativa lógica: captura de atención en el _Hero Section_ (H1 + CTAs), diferenciación operacional ( _Problema vs. Solución_ ), especialización funcional ( _Módulos de Cuidadoras y Familias_ ), y cierre comercial con precios y FAQ.

- **Diseño Inclusivo y Accesibilidad:** Se planificó una escala tipográfica con jerarquías claras (H1, H2, H3 y cuerpo) manteniendo un tamaño mínimo de fuente de 16px para párrafos, asegurando legibilidad para personas de mayor edad o con fatiga visual. Las áreas de toque ( _touch targets_ ) de los botones se diseñaron con un mínimo de 48px de alto para facilitar la interacción tanto en dispositivos móviles como mediante navegación por teclado o puntero.

![Wireframe 1 - Landing Page](assets/images/landing/wireframe1lp.jpeg)
![Wireframe 2 - Landing Page](assets/images/landing/wireframe2lp.jpeg)
![Wireframe 3 - Landing Page](assets/images/landing/wireframe3lp.jpeg)
![Wireframe 4 - Landing Page](assets/images/landing/wireframe4lp.jpeg)
![Wireframe 5 - Landing Page](assets/images/landing/wireframe5lp.jpeg)
![Wireframe 6 - Landing Page](assets/images/landing/wireframe6lp.jpeg)
![Wireframe 7 - Landing Page](assets/images/landing/wireframe7lp.jpeg)
![Wireframe 8 - Landing Page](assets/images/landing/wireframe8lp.jpeg)
![Wireframe 9 - Landing Page](assets/images/landing/wireframe9lp.jpeg)

### 4.3.2 Landing Page Mock-up

Los Mock-ups de alta fidelidad para _Desktop Web Browser_ y _Mobile Web Browser_ materializan la arquitectura definida aplicando rigurosamente el _Design System_ de **Vitalita**:

- **Aplicación del Design System:** Se implementaron componentes atómicos estandarizados (botones con estados _default_, _hover_ y _active_, tarjetas contenedoras con esquinas redondeadas y sombras suaves, e íconos vectoriales del sistema). Los contenedores emplean estilos de _glassmorphism_ (traslucidez suave con gradientes de azul) para diferenciar capas de contenido sin perder la continuidad visual del fondo.
- **Elementos de Diseño y Composición:** Se incorporaron renderizados 3D temáticos (corazón anatómico estilizado en el Hero, hélice de ADN, íconos volumétricos) para elevar la calidad estética y comunicar autoridad en salud digital. La tipografía sans-serif limpia garantiza un contraste óptimo (cumpliendo con los estándares de la norma WCAG 2.1 AA).
- **Diseño Inclusivo y Adaptabilidad (Responsive):** En la versión _Mobile Web Browser_, la navegación superior colapsa en un menú hamburguesa desplegable para optimizar el espacio en pantalla. Las tarjetas comparativas y los módulos de usuario se reordenan verticalmente en una sola columna, manteniendo márgenes laterales de seguridad y conservando los patrones de interacción accesibles para ser operados con una sola mano.

![Mockup 1 - Landing Page](assets/images/landing/mockup1lp.jpeg)
![Mockup 2 - Landing Page](assets/images/landing/mockup2lp.jpeg)
![Mockup 3 - Landing Page](assets/images/landing/mockup3lp.jpeg)
![Mockup 4 - Landing Page](assets/images/landing/mockup4lp.jpeg)
![Mockup 5 - Landing Page](assets/images/landing/mockup5lp.jpeg)
![Mockup 6 - Landing Page](assets/images/landing/mockup6lp.jpeg)
![Mockup 7 - Landing Page](assets/images/landing/mockup7lp.jpeg)
![Mockup 8 - Landing Page](assets/images/landing/mockup8lp.jpeg)
![Mockup 9 - Landing Page](assets/images/landing/mockup9lp.jpeg)

## 4.4. Web Applications UX/UI Design.

En esta sección se presenta la propuesta de diseño UX/UI de las aplicaciones web de Vitalita, describiendo la estructura visual, los elementos de interfaz y los patrones de interacción que guían la experiencia de los usuarios.

El diseño está orientado a los dos segmentos principales del sistema: enfermeras o cuidadores de adultos mayores y familiares, priorizando una interacción clara, eficiente y alineada con sus necesidades de seguimiento y cuidado. Asimismo, se asegura la coherencia con los Style Guidelines y la Information Architecture, garantizando una experiencia intuitiva, organizada y consistente en toda la plataforma.

### 4.4.1. Web Applications Wireframes.

![Wireframe Protito 1](assets/images/figures/Wireframe1-prototipo.png)

![Wireframe Protito 2](assets/images/figures/Wireframe2-prototipo.png)

![Wireframe Protito 3](assets/images/figures/Wireframe3-prototipo.png)

![Wireframe Protito 4](assets/images/figures/Wireframe4-prototipo.png)

![Wireframe Protito 5](assets/images/figures/Wireframe5-prototipo.png)

### 4.4.2. Web Applications Wireflow Diagrams.

El wireflow describe cómo se enlazan las pantallas principales mediante los wireframes de 4.4.1 y la acción del usuario que lleva de una a otra. Las pantallas que esos wireframes no cubren aparecen como cajas punteadas con el texto "Sin wireframe en 4.4.1".

#### Cuidadora: del registro al seguimiento diario

Parte del acceso con selección de rol, continúa con el registro y llega al resumen de salud y a las notas del paciente. No hay wireframe del registro de la cuidadora ni del registro del adulto mayor. El resumen de salud muestra los signos vitales, pero no hay wireframe del formulario para registrarlos.

![Wireflow de la cuidadora](assets/images/ux/wireflow-caregiver.png)

_Figura 6. Wireflow de la cuidadora: registro, adulto mayor, reporte diario y signos vitales._

#### Familiar: de la invitación al panel de solo lectura

La cuidadora inicia el recorrido desde la opción "Familiares" de su menú. No hay wireframe de la invitación, del registro con código ni del panel de solo lectura. El wireframe de acceso incluye la opción "Familiar" para los ingresos posteriores.

![Wireflow del familiar](assets/images/ux/wireflow-family.png)

_Figura 7. Wireflow del familiar: invitación, registro con código y panel de solo lectura._

#### Suscripción: de los planes al resultado del pago

Los wireframes de 4.4.1 no cubren ninguna pantalla de este recorrido (planes, checkout, confirmación o rechazo), por lo que el diagrama solo representa la secuencia y las acciones. Ante un rechazo, la cuidadora puede reintentar el pago.

![Wireflow de la suscripción](assets/images/ux/wireflow-subscription.png)

_Figura 8. Wireflow de la suscripción: planes, checkout y confirmación o rechazo._

### 4.4.3. Web Applications Mock-ups.

![Mockup Protito 1](assets/images/figures/Mockup-prototipo1.png)

![Mockup Protito 2](assets/images/figures/Mockup-prototipo2.png)

![Mockup Protito 3](assets/images/figures/Mockup-prototipo3.png)

![Mockup Protito 4](assets/images/figures/Mockup-prototipo4.png)

![Mockup Protito 5](assets/images/figures/Mockup-prototipo5.png)

![Mockup Protito 1-2](assets/images/figures/Mockup-prototipo1-2.png)

![Mockup Protito 2-2](assets/images/figures/Mockup-prototipo2-2.png)

![Mockup Protito 3-2](assets/images/figures/Mockup-prototipo3-2.png)

![Mockup Protito 4-2](assets/images/figures/Mockup-prototipo4-2.png)

![Mockup Protito 5-2](assets/images/figures/Mockup-prototipo5-2.png)

![Mockup Protito 6-2](assets/images/figures/Mockup-prototipo6-2.png)

### 4.4.4. Web Applications User Flow Diagrams.

Los user flows detallan las decisiones y los caminos de error de los recorridos principales, con los nombres de pantalla y las rutas de la Web Application.

#### Registro e inicio de sesión por rol

Cubre el alta de la cuidadora, el alta del familiar por invitación y el ingreso según el rol (US05, US06 y US31).

![User flow de registro e inicio de sesión](assets/images/ux/userflow-access.png)

_Figura 9. User flow de registro e inicio de sesión por rol._

#### Adulto mayor y monitoreo diario

Cubre el registro del adulto mayor con el límite de uno en el plan Freemium y el registro de reportes diarios y signos vitales (US07, US10, US13 y US14).

![User flow de adulto mayor y monitoreo](assets/images/ux/userflow-monitoring.png)

_Figura 10. User flow de adulto mayor y monitoreo diario._

#### Invitación, aceptación y revocación de familiares

Cubre la invitación, la creación de la cuenta con código, el acceso de solo lectura y su revocación (US11, US22, US31 y US32).

![User flow de acceso familiar](assets/images/ux/userflow-family-access.png)

_Figura 11. User flow de invitación, aceptación y revocación de familiares._

#### Mejora de plan y pago con Culqi

Cubre la elección del plan, el pago aprobado o rechazado, con reintento sobre la misma suscripción pendiente, y la consulta de la suscripción (US28, US29 y US38).

![User flow de pago con Culqi](assets/images/ux/userflow-payment.png)

_Figura 12. User flow de mejora de plan y pago con Culqi._

## 4.5. Web Applications Prototyping.

El diseño se prototipó primero en Figma, a partir de wireframes y mock-ups. El archivo enlazado contiene los wireframes y mock-ups del Landing Page; no incluye las pantallas de la Web Application.

**Figma:** [https://www.figma.com/design/mfSbwTWIgd56pQFabKXE20/Landing-Page?node-id=0-1&p=f](https://www.figma.com/design/mfSbwTWIgd56pQFabKXE20/Landing-Page?node-id=0-1&p=f)

En el caso de la Web Application, cuyo punto de partida son los wireframes y mock-ups de 4.4, el diseño se refinó después directamente en el código (Vue 3 y PrimeVue), iterando sobre los componentes reales en lugar de mantener el archivo de Figma. Por eso la versión final difiere del diseño inicial.

El prototipo de alta fidelidad final es la Web Application desplegada ([https://vitalita-frontend.onrender.com](https://vitalita-frontend.onrender.com)), integrada con Vitalita API. Cubre los recorridos de la cuidadora (registro, adultos mayores, monitoreo diario, invitación de familiares, planes y pago) y del familiar (registro con código y panel de solo lectura). Las evidencias correspondientes se presentan en el Sprint 4 (sección 5.2.4.5).

## 4.6. Domain-Driven Software Architecture

En esta sección se presenta el modelado del dominio de Vitalita y la representación de su arquitectura de software aplicando C4 Model. El punto de partida es el Big Picture EventStorming del capítulo II, sobre el cual se profundiza hasta identificar bounded contexts, aggregates, commands, policies y read models.

### 4.6.1. Design-Level EventStorming

Se utilizó la guía de Philippe Bourgau, proporcionada en la rúbrica del Final Project Statement, para llevar a cabo el proceso de Design-Level EventStorming con el objetivo de identificar los Bounded Contexts, siguiendo sus etapas:

- Unstructured Exploration
- Timelines
- Pain Points
- Pivotal Points
- Commands
- Policies
- Read Models
- External Systems
- Aggregates
- Bounded Contexts

Como resultado se identificaron siete bounded contexts, cuya nomenclatura corresponde a los sub-dominios habituales de una plataforma SaaS orientada a negocios de servicio:

| **Bounded Context**                  | **Tipo**   | **Responsabilidad**                                                          | **User Stories**                  |
| ------------------------------------ | ---------- | ---------------------------------------------------------------------------- | --------------------------------- |
| Identity and Access Management       | Supporting | Cuentas, autenticación y autorización por rol.                               | US05, US06, US31, TS01            |
| Profiles Management                  | Supporting | Perfiles de cuidadoras y familiares, adultos mayores y accesos familiares.   | US07–US11, US32, US35, TS02, TS03 |
| Service Execution and Monitoring     | **Core**   | Reportes diarios, signos vitales, medicación, citas, exámenes y actividades. | US13–US18, US20, TS04, TS05       |
| Resource and Asset Management        | Supporting | Evidencias fotográficas, documentos clínicos y resumen de emergencia.        | US19, US26, US37, TS06            |
| Dashboard and Analytics              | **Core**   | Panel consolidado e historial cronológico para el familiar.                  | US22, US23, US36, TS07            |
| Service Design and Planning          | Supporting | Recordatorios, notificaciones y calendario del cuidado.                      | US24, US25, US33, US34, TS08      |
| Subscriptions and Payment Management | Supporting | Planes, límites, suscripciones y pagos.                                      | US28, US29, US38, TS09, TS10      |

Service Execution and Monitoring y Dashboard and Analytics son los contextos core porque concentran la propuesta de valor: registrar el cuidado y hacerlo visible para la familia. El sub-dominio _Loyalty and Engagement_ quedó fuera del alcance del MVP.

Las User Stories US01–US04, US39 y US40 corresponden al Landing Page, que no constituye un bounded context sino un producto de presentación del modelo de negocio.

### 4.6.2. Software Architecture Context Diagram

El diagrama de contexto presenta una visión de alto nivel del sistema Vitalita, mostrando su interacción con los dos segmentos objetivo y los servicios externos con los que se integra, sin entrar en detalles técnicos internos.

![Software Architecture Context Diagram](assets/images/diagrams/C3_context-diagram.png)

La cuidadora alimenta el sistema y gestiona su suscripción; el familiar consulta el seguimiento y recibe avisos. Hacia afuera, Vitalita se integra con cuatro servicios externos: Culqi como pasarela de pagos, por su soporte de tarjetas, Yape y pago en efectivo en el mercado peruano y por contar con un ambiente de integración para pruebas; Resend para el correo transaccional; Cloudinary para almacenar las evidencias fotográficas y los documentos generados; y Twilio para notificaciones por SMS en escenarios de demostración. Cada uno se consume mediante un adaptador, de modo que sustituirlo por una alternativa evaluada (Niubiz o Izipay, Amazon S3, SendGrid) no afectaría al modelo de dominio.

### 4.6.3. Software Architecture Container Diagrams

El diagrama de contenedores descompone el sistema en sus unidades de despliegue independientes, mostrando cómo se distribuyen las responsabilidades, las tecnologías empleadas y la forma en que se comunican entre sí.

![Software Architecture Container Diagram](assets/images/diagrams/C3_containers_diagram.png)

| **Container**   | **Tecnología**                    | **Responsabilidad**                                       |
| --------------- | --------------------------------- | --------------------------------------------------------- |
| Landing Page    | HTML5, CSS3, JavaScript           | Presenta el modelo de negocio y redirige a la aplicación. |
| Web Application | Vue 3, PrimeVue, Axios            | Interfaz de cuidadoras y familiares.                      |
| Vitalita API    | ASP.NET Core 10, EF Core, MediatR | Lógica de dominio y servicios RESTful.                    |
| Database        | TiDB Cloud (compatible con MySQL) | Persistencia de la solución.                              |

La Web Application nunca accede a la base de datos: toda comunicación ocurre mediante JSON sobre HTTPS con autenticación por token JWT. La API persiste con Entity Framework Core y encapsula cada proveedor externo en un adaptador.

La API se implementa como **monolito modular**: los siete bounded contexts residen en un mismo proceso desplegable, pero mantienen fronteras estrictas a nivel de código. El alcance del proyecto define un RESTful API de elaboración interna, y la arquitectura orientada a servicios se cumple con la separación entre frontend y backend, no con fragmentar el backend en múltiples procesos. Un bounded context es una frontera del modelo, no del despliegue, por lo que esta decisión es consistente con Domain-Driven Design y permite extraer cualquier contexto como servicio independiente más adelante.

### 4.6.4. Software Architecture Components Diagrams

El diagrama de componentes profundiza en cada contenedor, detallando los módulos internos que lo conforman, sus responsabilidades y la forma en que interactúan entre sí.

#### Vitalita API

La siguiente vista presenta la organización general de **Vitalita API**, donde los componentes se agrupan según los bounded contexts definidos para el dominio de Vitalita.

![Vitalita API Components Overview](assets/images/diagrams/C3_API_Overview.png)

Cada bounded context mantiene una estructura interna organizada en cuatro capas:

- **Interface:** contiene los controllers encargados de exponer los endpoints REST.
- **Application:** coordina los casos de uso mediante command services y query services.
- **Domain:** contiene los aggregates, entidades y reglas de negocio propias del contexto.
- **Infrastructure:** implementa la persistencia mediante Entity Framework Core y los adaptadores hacia servicios externos.

Esta separación permite mantener responsabilidades claras dentro de la API y evita que los controllers accedan directamente a la base de datos o contengan lógica de negocio.

Los bounded contexts tampoco dependen directamente de los modelos internos de otros contextos. Para las consultas se utilizan **interfaces publicadas**; por ejemplo, Dashboard and Analytics consume `Profile Read Contract` y `Care Read Contract`, mientras que Profiles Management consulta `Plan Entitlement Contract` para verificar si el plan contratado permite registrar otro adulto mayor.

Para las reacciones entre módulos se emplean **eventos de dominio in-process** mediante MediatR. De esta forma, eventos como `AppointmentScheduled` pueden generar un recordatorio y `FamilyAccessInvited` puede iniciar el envío de una invitación, manteniendo desacoplados los contextos involucrados.

#### Web Application

La siguiente vista muestra la estructura interna de la **Web Application**, desarrollada con Vue 3 y responsable de proporcionar la interfaz utilizada por cuidadoras y familiares.

![Web Application Component Diagram](assets/images/diagrams/C3_WebApplication.png)

El router controla la navegación y aplica los guards según el rol, apoyándose en el auth store que conserva el token. Las vistas están separadas por dominio y todas consumen la API mediante un único cliente Axios que inyecta el token automáticamente.

#### 1. Component Diagram - Identity and Access Management (IAM)

![Component Diagram - Identity and Access Management](assets/images/diagrams/C3_Identity.png)

Gestiona el alta de cuentas y la autenticación. El agregado User concentra credenciales, rol y estado; ITokenService e IPasswordHasher abstraen la emisión de tokens y la protección de contraseñas.

#### 2. Component Diagram - Profiles Management

![Component Diagram - Profiles Management](assets/images/diagrams/C3_Profiles.png)

Administra los perfiles de cuidadoras y familiares, los adultos mayores y la entidad FamilyAccess, que autoriza a un familiar a consultar a un paciente. Publica Profile Read Contract para que otros contextos validen el acceso, y consulta Plan Entitlement Contract antes de permitir registrar un adulto mayor adicional.

#### 3. Component Diagram - Service Execution and Monitoring

![Component Diagram - Service Execution and Monitoring](assets/images/diagrams/C3_ServiceExecution.png)

Contexto core. Contiene los aggregates DailyReport, Medication, MedicalAppointment y MedicalExam, junto con las entidades VitalSign, MedicationAdministration y CareActivity. Publica Care Read Contract hacia Dashboard and Analytics y Resource and Asset Management.

#### 4. Component Diagram - Resource and Asset Management

![Component Diagram - Resource and Asset Management](assets/images/diagrams/C3_Assets.png)

Administra los archivos del seguimiento clínico. ClinicalAsset representa el archivo almacenado, ExamEvidence lo vincula con su examen y EmergencyReport registra el documento generado con su estado. IFileStorage abstrae el almacenamiento de objetos.

#### 5. Component Diagram - Dashboard and Analytics

![Component Diagram - Dashboard and Analytics](assets/images/diagrams/C3_Dashboard.png)

Contexto core. No contiene aggregates propios: `FamilyDashboard` y `PatientHistory` son **read models** que proyectan información ya registrada en otros contextos, obtenida mediante las interfaces publicadas.

#### 6. Component Diagram - Service Design and Planning

![Component Diagram - Service Design and Planning](assets/images/diagrams/C3_Planning.png)

Programa y despacha recordatorios y notificaciones a partir de los eventos de dominio. El procesador de trabajos en segundo plano (Hangfire) es un componente interno de la API, no un contenedor aparte, porque se ejecuta en el mismo proceso.

#### 7. Component Diagram - Subscription and Payment Management

![Component Diagram - Subscription and Payment Management](assets/images/diagrams/C3_Subscriptions.png)

Administra el catálogo de planes, las suscripciones y los pagos. El agregado Plan define el límite maxOlderAdults, que conecta la gestión de múltiples pacientes con el plan contratado. Culqi se aísla mediante IPaymentGateway, que actúa como capa anticorrupción.

## 4.7. Software Object-Oriented Design

### 4.7.1. Class Diagrams

#### Identity and Access Management

![Identity and Access Management Class Diagram](assets/images/diagrams/class-diagram-1.png)

Este bounded context administra las cuentas y el acceso de los usuarios de Vitalita. `User` actúa como Aggregate Root y concentra las credenciales, rol y estado de la cuenta, mientras que `Email` se representa como un Value Object. Las interfaces `IUserRepository`, `ITokenService` e `IPasswordHasher` abstraen la persistencia, generación de tokens y protección de contraseñas necesarias para el proceso de autenticación.

#### Profiles Management

![Profiles Management Class Diagram](assets/images/diagrams/class-diagram-2.png)

Este bounded context administra la información de cuidadoras, familiares y adultos mayores. `OlderAdult` representa el perfil principal del paciente, mientras que `FamilyAccess` controla la autorización de los familiares para consultar su información. El modelo permite que una cuidadora gestione varios adultos mayores y que cada adulto mayor pueda tener múltiples familiares autorizados.

#### Service Execution and Monitoring

![Service Execution and Monitoring Class Diagram](assets/images/diagrams/class-diagram-3.png)

Este bounded context concentra el seguimiento diario del adulto mayor, incluyendo reportes, signos vitales, medicamentos, citas médicas, exámenes y actividades de cuidado. Las entidades representan los principales registros clínicos y operativos, mientras que `ICareRecordRepository` abstrae su persistencia dentro del sistema.

#### Resource and Asset Management

![Resource and Asset Management Class Diagram](assets/images/diagrams/class-diagram-4.png)

Este bounded context administra los archivos relacionados con el seguimiento clínico de Vitalita, como evidencias fotográficas de exámenes, documentos y reportes de emergencia en PDF. `ClinicalAsset` representa los archivos almacenados, mientras que `ExamEvidence` los vincula con los exámenes y `EmergencyReport` representa los informes generados para situaciones de emergencia.

#### Dashboard and Analytics

![Dashboard and Analytics Class Diagram](assets/images/diagrams/class-diagram-5.png)

Este bounded context proporciona al familiar autorizado una vista consolidada del seguimiento del adulto mayor. `FamilyDashboard` resume la información más relevante, mientras que `PatientHistory` organiza cronológicamente los registros mediante `HistoryEntry`. La interfaz `IDashboardRepository` abstrae las consultas necesarias para obtener el panel y el historial del paciente.

#### Service Design and Planning

![Service Design and Planning Class Diagram](assets/images/diagrams/class-diagram-6.png)

Este bounded context administra los recordatorios y notificaciones de Vitalita. `Reminder` representa actividades programadas como citas, medicamentos o terapias, mientras que `Notification` gestiona los avisos enviados a los usuarios ante actualizaciones relevantes. Las interfaces abstraen la persistencia y el mecanismo utilizado para enviar las notificaciones.

#### Subscriptions and Payment Management

![Subscriptions and Payment Management Class Diagram](assets/images/diagrams/class-diagram-7.png)

Este bounded context administra los planes, suscripciones y pagos de Vitalita. `Plan` define las características de cada modalidad del servicio, `Subscription` representa la contratación realizada por el usuario y `Payment` registra las transacciones asociadas. Las interfaces abstraen la persistencia de las suscripciones y la integración con las pasarelas de pago externas.

#### General Class Diagram

![General Class Diagram](assets/images/diagrams/general-class-diagram.png)

El diagrama general de clases presenta una vista consolidada del modelo de dominio de Vitalita, integrando en un solo gráfico las entidades principales de los siete bounded contexts definidos en la arquitectura. Para mantener la legibilidad, se representaron únicamente los aggregate roots, entidades y read models más relevantes del sistema, así como sus relaciones esenciales. Se excluyeron elementos de infraestructura como repositories, services, controllers y adapters, ya que su inclusión incrementaría innecesariamente la complejidad del diagrama y dificultaría su lectura.

## 4.8. Database Design

### 4.8.1. Database Diagrams

#### Identity and Access Management

![Identity and Access Management Database Diagram](assets/images/diagrams/database-diagram-1.png)

El diseño de base de datos de este bounded context se centra en la tabla `users`, encargada de almacenar las cuentas de los usuarios de Vitalita. La dirección de correo electrónico se mantiene como valor único, mientras que la contraseña se almacena únicamente mediante su hash. Las columnas `role` y `status` restringen los valores permitidos para el tipo de usuario y el estado de la cuenta.

#### Profiles Management

![Profiles Management Database Diagram](assets/images/diagrams/database-diagram-2.png)

Este bounded context persiste la información de cuidadoras, familiares y adultos mayores. La tabla `older_adults` se relaciona con la cuidadora responsable, mientras que `family_access` permite asociar múltiples familiares autorizados a un adulto mayor y controlar el estado de dicho acceso.

#### Service Execution and Monitoring

![Service Execution and Monitoring Database Diagram](assets/images/diagrams/database-diagram-3.png)

Este bounded context almacena los principales registros del seguimiento diario del adulto mayor, incluyendo reportes, signos vitales, medicamentos, administraciones, citas, exámenes y actividades de cuidado. Las relaciones permiten asociar los signos vitales con un reporte diario y registrar múltiples administraciones para cada medicamento.

#### Resource and Asset Management

![Resource and Asset Management Database Diagram](assets/images/diagrams/database-diagram-4.png)

Este bounded context almacena los metadatos de archivos clínicos de Vitalita. `clinical_assets` centraliza la información de los archivos almacenados, `exam_evidence` relaciona evidencias fotográficas con exámenes médicos y `emergency_reports` registra los informes PDF generados para situaciones de emergencia.

#### Dashboard and Analytics

![Dashboard and Analytics Database Diagram](assets/images/diagrams/database-diagram-5.png)

Este bounded context consolida información proveniente de otros módulos para mostrar al familiar autorizado el estado actual y el historial del adulto mayor. Debido a su naturaleza orientada a consultas, se propone utilizar vistas o proyecciones de lectura en lugar de nuevas tablas que dupliquen la información clínica existente.

#### Service Design and Planning

![Service Design and Planning Database Diagram](assets/images/diagrams/database-diagram-6.png)

Este bounded context persiste la programación de recordatorios y las notificaciones enviadas a los usuarios. La tabla `reminders` almacena los eventos programados relacionados con citas, medicamentos, terapias u otros registros, mientras que `notifications` registra los mensajes generados y su estado de entrega y lectura.

#### Subscriptions and Payment Management

![Subscriptions and Payment Management Database Diagram](assets/images/diagrams/database-diagram-7.png)

Este bounded context persiste los planes disponibles, las suscripciones contratadas por los usuarios y los pagos asociados. `plans` define las características y límites de cada modalidad del servicio, `subscriptions` registra la relación entre un usuario y un plan, y `payments` mantiene el historial de transacciones realizadas mediante los diferentes medios de pago contemplados por Vitalita.

#### General Database Diagram

![General Database Diagram](assets/images/diagrams/general-database-diagram.png)

El diagrama general de base de datos presenta una vista consolidada de la persistencia de Vitalita, integrando las principales tablas de los bounded contexts en un único modelo relacional. Con el objetivo de mantener la legibilidad del gráfico, se muestran únicamente las entidades persistentes principales, sus claves primarias, las claves foráneas relevantes y las relaciones esenciales entre ellas. El modelo se articula principalmente alrededor de users y older_adults, desde donde se relacionan los registros de seguimiento diario, recursos clínicos, recordatorios, notificaciones y suscripciones.

# Capítulo V: Product Implementation, Validation & Deployment

En este capítulo se documenta la configuración del entorno de desarrollo, la gestión del código fuente, las convenciones de implementación, el despliegue y las evidencias correspondientes a los cuatro Sprints de Vitalita: Landing Page (Sprint 1), Web Application (Sprint 2), RESTful API (Sprint 3) y versión final integrada (Sprint 4).

---

## 5.1. Software Configuration Management

La gestión de configuración de software de Vitalita define las herramientas, convenciones y procedimientos utilizados por el equipo para organizar el trabajo, desarrollar los productos digitales, mantener la trazabilidad de los cambios y desplegar las versiones correspondientes.

### 5.1.1. Software Development Environment Configuration

Las herramientas empleadas por el equipo se organizan de acuerdo con su propósito dentro del proyecto.

#### Project Management

- **Trello (SaaS/Application):** herramienta utilizada para organizar el Product Backlog, Sprint Backlog y las tareas correspondientes a cada integrante mediante un tablero Kanban.  
  **Vitalita Board:** [https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026](https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026)

- **Zoom (SaaS/Application):** plataforma utilizada para realizar reuniones virtuales de planificación, coordinación y revisión del avance del equipo.

- **WhatsApp (SaaS/Application):** medio de comunicación utilizado para coordinaciones rápidas, consultas y seguimiento cotidiano entre los integrantes.

#### Product UX/UI Design & Architecture

- **Figma (SaaS/Application):** herramienta colaborativa utilizada para diseñar wireframes, mock-ups y prototipos del Landing Page y de la Web Application.

- **Miro (SaaS/Application):** herramienta utilizada para actividades colaborativas de modelado, incluyendo Big Picture EventStorming y Design-Level EventStorming.

- **Structurizr (SaaS/Application):** herramienta utilizada para documentar la arquitectura de software mediante C4 Model y Structurizr DSL.

#### Software Development

- **WebStorm e IntelliJ IDEA (Application):** IDE utilizados para el desarrollo del Landing Page y de la Web Application.
- **Rider (Application):** IDE utilizado para el desarrollo de Vitalita API con C#, ASP.NET Core y Entity Framework Core.
- **Vue 3, Vite, Pinia, Vue Router, Vue I18n, PrimeVue y Axios:** framework y librerías de la Web Application, organizada por bounded contexts con capas domain, application, infrastructure y presentation.
- **.NET 10 y ASP.NET Core:** plataforma de Vitalita API, organizada por bounded contexts (IAM, Profiles, Monitoring, Subscriptions, entre otros) con arquitectura en capas y DDD.
- **Entity Framework Core 10 con MySql.EntityFrameworkCore:** ORM utilizado para la persistencia y las migraciones, que se aplican automáticamente al iniciar la API.
- **Git (Application):** sistema de control de versiones distribuido.
- **GitHub (SaaS):** alojamiento de los cuatro repositorios de la organización Mobvite, pull requests y revisión de cambios.  
  **Organization:** [https://github.com/Mobvite](https://github.com/Mobvite)

#### Database Management

- **TiDB Cloud Starter (SaaS):** base de datos relacional compatible con MySQL, alojada en AWS (us-west-2), utilizada como persistencia de Vitalita API en producción. Se utiliza además una base separada para pruebas de desarrollo, de modo que las migraciones nuevas se validan antes de llegar a producción.

#### Software Testing

- **xUnit y Microsoft.AspNetCore.Mvc.Testing:** pruebas unitarias y de integración de Vitalita API.
- **Node.js Test Runner (`node --test`):** pruebas unitarias de assemblers, stores y flujos de la Web Application.
- **Google Chrome y Chrome DevTools:** validación visual, responsive, de red y de consola del Landing Page y de la Web Application.

#### Software Documentation

- **Markdown:** formato utilizado para mantener la documentación del proyecto como Docs-as-Code dentro del repositorio `Vitalita-Report`.

- **GitHub:** plataforma utilizada también como repositorio principal de la documentación y de sus assets.

#### Deployment & Integration

- **GitHub Pages:** publicación del Landing Page.
- **Render (PaaS):** publicación de la Web Application y de Vitalita API; la API se construye con Docker.
- **Culqi (SaaS):** pasarela de pagos peruana para el cobro de suscripciones con tarjeta y Yape. La llave secreta se configura solo en el servidor.
- **Scalar y OpenAPI:** documentación interactiva de los endpoints de Vitalita API.

---

### 5.1.2. Source Code Management

Vitalita utiliza **Git** como sistema de control de versiones y **GitHub** como plataforma de alojamiento y colaboración.

**GitHub Organization:** [https://github.com/Mobvite](https://github.com/Mobvite)

**Project Report Repository:** [https://github.com/Mobvite/Vitalita-Report](https://github.com/Mobvite/Vitalita-Report)

**Landing Page Repository:** [https://github.com/Mobvite/langing-page](https://github.com/Mobvite/langing-page)

**Web Application Repository:** [https://github.com/Mobvite/vitalita-frontend](https://github.com/Mobvite/vitalita-frontend)

**RESTful API Repository:** [https://github.com/Mobvite/vitalita-backend](https://github.com/Mobvite/vitalita-backend)

Cada producto se mantiene en un repositorio propio y todos aplican **GitFlow**.

#### Main Branches

- `main`: versión estable y desplegada. Render y GitHub Pages publican desde esta rama.
- `develop`: rama de integración del Sprint. Toda funcionalidad llega a ella mediante un pull request.

#### Supporting Branches

- `feature/<context>-<description>`: nueva funcionalidad, creada desde `develop`.
- `fix/<description>`: corrección sobre `develop`.
- `docs/<description>` y `chore/<description>`: documentación y mantenimiento.
- `release/vX.Y.Z` y `hotfix/<description>`: preparación de una versión y corrección urgente sobre `main`.

#### Flujo de trabajo

1. Se crea la rama de apoyo desde `develop` actualizado.
2. Se trabaja con commits pequeños que siguen Conventional Commits.
3. Se abre un pull request hacia `develop`, con la descripción de los cambios y las pruebas realizadas.
4. Tras la revisión se integra el pull request y se elimina la rama.
5. Al cerrar el incremento, `develop` se integra en `main` mediante un pull request, lo que dispara el despliegue.

Ejemplos reales de ramas:

```text
feature/backend-api-integration
feature/profiles-monitoring-api
feature/subscriptions
feature/scalar-api-docs
docs/report-cleanup
chore/remove-outdated-docs
```

#### Semantic Versioning

El equipo utiliza Semantic Versioning siguiendo el formato:

```text
MAJOR.MINOR.PATCH
```

- **MAJOR:** cambio incompatible con versiones anteriores.
- **MINOR:** incorporación de nueva funcionalidad compatible.
- **PATCH:** corrección o ajuste menor compatible.

#### Conventional Commits

Para mantener un historial legible y trazable se utilizan mensajes siguiendo Conventional Commits:

```text
<type>(optional-scope): description
```

Tipos principales:

- `feat`: nueva funcionalidad.
- `fix`: corrección de error.
- `docs`: cambios en documentación.
- `style`: cambios de formato sin modificar comportamiento.
- `refactor`: reorganización del código sin agregar funcionalidad.
- `test`: incorporación o modificación de pruebas.
- `chore`: tareas de mantenimiento o configuración.

Ejemplos:

```text
feat(iam): sign in against the vitalita api
feat(subscriptions): add culqi payment gateway and simulated fallback
fix(profiles): share concurrent profile loads
test(subscriptions): add domain, command service and gateway unit tests
docs(report): number figures in order of appearance
chore(report): remove outdated docs folder
```

---

### 5.1.3. Source Code Style Guide & Conventions

Como convención general, los nombres de clases, componentes, variables, funciones, servicios, entidades y demás elementos técnicos se escriben en **inglés**.

#### HTML

- Uso de HTML5 semántico.
- Etiquetas y atributos en minúsculas.
- Correcto anidamiento de elementos.
- Nombres de archivos en minúsculas y separados mediante guiones cuando corresponda.
- Uso de atributos `alt`, `aria-label`, `aria-expanded` y otros elementos de accesibilidad cuando sean necesarios.
- Evitar estilos inline.
- Mantener una estructura legible y correctamente indentada.

#### CSS

- Uso de `kebab-case` para nombres de clases.
- Uso de CSS Custom Properties para valores reutilizables y design tokens.
- Organización de estilos por secciones o componentes.
- Uso de Flexbox, Grid y Media Queries para responsive design.
- Evitar duplicación innecesaria de reglas.
- Evitar valores excesivamente específicos cuando una regla reutilizable resulte suficiente.

Ejemplo:

```css
.pricing-card {
  display: flex;
  flex-direction: column;
}
```

#### JavaScript

- Uso de `camelCase` para variables y funciones.
- Uso de `PascalCase` para clases cuando corresponda.
- Uso de `const` por defecto y `let` únicamente cuando una variable requiera reasignación.
- No utilizar `var`.
- Separar responsabilidades en funciones pequeñas.
- Utilizar nombres descriptivos en lugar de abreviaturas poco claras.
- Mantener la interacción con el DOM centralizada en los scripts correspondientes.

Ejemplo:

```javascript
const languageToggle = document.querySelector("#lang-toggle");

function updateLanguage(language) {
  // ...
}
```

#### Vue 3

Para la Web Application se seguirán las siguientes convenciones:

- Componentes en `PascalCase`.
- Props y variables JavaScript en `camelCase`.
- Organización por funcionalidades o dominios.
- Uso de Vue Router para navegación.
- Uso de Pinia para estado compartido.
- Consumo de la API mediante un cliente Axios centralizado.
- Evitar lógica de negocio dentro de componentes visuales.

#### C# / ASP.NET Core

- Clases, records, interfaces, métodos públicos y propiedades en `PascalCase`.
- Variables locales y parámetros en `camelCase`.
- Interfaces con prefijo `I`.
- Una responsabilidad principal por clase.
- Controllers sin reglas de negocio y sin acceso directo al `DbContext`.
- Application Services para coordinar casos de uso.
- Domain Layer para reglas e invariantes.
- Infrastructure para persistencia y adaptadores externos.
- Uso de `async/await` para operaciones de I/O.

Ejemplo:

```csharp
public interface IOlderAdultRepository
{
    Task<OlderAdult?> FindByIdAsync(Guid olderAdultId);
}
```

#### REST API

- Recursos expresados mediante sustantivos.
- Uso coherente de verbos HTTP.
- Endpoints en minúsculas.
- Respuestas HTTP acordes al resultado de la operación.
- Intercambio de información en JSON.
- Rutas en plural y en kebab-case bajo `/api/v1` (por ejemplo, `/older-adults`, `/family-access`).
- Errores con el formato ProblemDetails (RFC 7807) y mensajes localizados en inglés y español.
- Sin DELETE para los datos clínicos: los registros se archivan, revocan o desactivan con PUT para conservar el historial.
- Documentación con OpenAPI y Scalar.

---

### 5.1.4. Software Deployment Configuration

#### Landing Page

La primera versión del Landing Page de Vitalita se despliega mediante **GitHub Pages**, permitiendo publicar el sitio estático directamente desde el repositorio.

**Repository:** [https://github.com/Mobvite/langing-page](https://github.com/Mobvite/langing-page)

**Deployment URL:** [https://mobvite.github.io/langing-page/](https://mobvite.github.io/langing-page/)

El flujo de despliegue utilizado consiste en:

1. Integrar en `main` la versión aprobada del Landing Page.
2. Acceder a `Settings > Pages` dentro del repositorio.
3. Configurar la fuente utilizada por GitHub Pages.
4. Publicar el sitio.
5. Validar la URL pública.
6. Verificar la carga de HTML, CSS, JavaScript e imágenes.
7. Comprobar la experiencia en desktop y mobile.

![GitHub Pages Configuration](assets/images/others/github-pages.png)

_Figura 13. Configuración de despliegue del Landing Page mediante GitHub Pages._

#### Web Application

La Web Application se publica en **Render** desde la rama `main` del repositorio `vitalita-frontend`. Render ejecuta `npm install` y `npm run build`, y sirve el contenido generado por Vite. La URL de la API se define con la variable `VITE_VITALITA_API_URL` del archivo `.env.production`.

**Repository:** [https://github.com/Mobvite/vitalita-frontend](https://github.com/Mobvite/vitalita-frontend)  
**Deployment URL:** [https://vitalita-frontend.onrender.com](https://vitalita-frontend.onrender.com)

#### Vitalita API

Vitalita API se publica en **Render** como servicio web a partir del `Dockerfile` del repositorio, en dos etapas: compilación con el SDK de .NET 10 e imagen final con el runtime de ASP.NET Core. Cada integración en `main` dispara un nuevo despliegue. Al iniciar, la API aplica las migraciones pendientes sobre TiDB Cloud.

La configuración se define solo con variables de entorno de Render, nunca en el repositorio:

| Variable                                                                 | Propósito                                              |
| ------------------------------------------------------------------------ | ------------------------------------------------------ |
| `ConnectionStrings__DefaultConnection`                                   | Conexión a TiDB Cloud con SSL obligatorio              |
| `Authentication__Jwt__Secret` y `Authentication__Jwt__ExpirationMinutes` | Firma y vigencia de los tokens JWT (máximo 15 minutos) |
| `Authentication__Admin__Email` y `Authentication__Admin__Password`       | Cuenta administradora inicial                          |
| `Cors__AllowedOrigins__0..n`                                             | Orígenes autorizados (Web Application y entorno local) |
| `Culqi__SecretKey`                                                       | Llave secreta de Culqi para el cobro de suscripciones  |

**Repository:** [https://github.com/Mobvite/vitalita-backend](https://github.com/Mobvite/vitalita-backend)  
**Base URL:** [https://vitalita-api.onrender.com/api/v1](https://vitalita-api.onrender.com/api/v1)  
**API Documentation (Scalar):** [https://vitalita-api.onrender.com/scalar](https://vitalita-api.onrender.com/scalar)  
**OpenAPI Document:** [https://vitalita-api.onrender.com/openapi/v1.json](https://vitalita-api.onrender.com/openapi/v1.json)

---

## 5.2. Landing Page, Services & Applications Implementation

En esta sección se documenta la implementación progresiva de los productos de Vitalita mediante cuatro Sprints: Landing Page (Sprint 1), Web Application (Sprint 2), RESTful API (Sprint 3) y versión final integrada (Sprint 4).

### 5.2.1. Sprint 1

Durante el Sprint 1, el equipo se enfocó en implementar y desplegar la primera versión del **Landing Page de Vitalita**, priorizando las User Stories US01–US04 del Product Backlog.

Estas historias permiten comunicar la propuesta de valor, presentar las funcionalidades principales, mostrar los planes del servicio y proporcionar los puntos de acceso hacia la experiencia web de Vitalita.

---

#### 5.2.1.1. Sprint Planning 1

La reunión de planificación del Sprint 1 se realizó de manera virtual mediante **Zoom** el **18 de septiembre de 2026 a las 12:00 PM**. Durante la sesión, el equipo acordó priorizar las User Stories vinculadas directamente al Landing Page debido a que este producto constituye el incremento de implementación requerido para AV1.

| **Sprint #**                       | **Sprint 1**                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Date**                           | 2026-09-18                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Time**                           | 12:00 PM                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **Location**                       | Reunión virtual mediante Zoom                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Prepared By**                    | Espinoza Lopez, Paul Alejandro Angel                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| **Attendees**                      | Espinoza Lopez, Paul Alejandro Angel / Navarro Chang, Alicia Avril / Roque Tello, Jack Eddie / Videla Ventura, Jorge Joseph / Yanac Flores, Gabriel Stefano                                                                                                                                                                                                                                                                                                                     |
| **Sprint 0 Review Summary**        | No aplica. Este es el primer Sprint de implementación del producto.                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Sprint 0 Retrospective Summary** | No aplica. Este es el primer Sprint de implementación del producto.                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Sprint 1 Goal**                  | Our focus is on delivering the first responsive version of the Vitalita Landing Page. We believe it provides caregivers, nurses and family members with a clear understanding of Vitalita's value proposition, main features and available plans. This will be confirmed when visitors can understand the purpose of the product, review its main capabilities and subscription alternatives, and access the registration or login entry points from the deployed Landing Page. |
| **Sprint 1 Velocity**              | 10 Story Points                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Sum of Story Points**            | 10 Story Points                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

Las User Stories seleccionadas para Sprint 1 corresponden directamente al alcance funcional del Landing Page:

| **User Story** | **Título**                                | **Story Points** | **Estado**    |
| -------------- | ----------------------------------------- | ---------------: | ------------- |
| US01           | Conocer la propuesta de valor de Vitalita |                3 | Done          |
| US02           | Consultar las funcionalidades principales |                3 | Done          |
| US03           | Consultar los planes del servicio         |                2 | Done          |
| US04           | Acceder a la experiencia web de Vitalita  |                2 | Done          |
| **Total**      |                                           |        **10 SP** | **Completed** |

> **Nota de trazabilidad:** los Story Points registrados en esta sección deben mantenerse iguales a los utilizados en el Product Backlog del Capítulo III.

> **Nota sobre US04:** el Landing Page implementa los puntos de acceso visuales hacia registro e inicio de sesión. La navegación hacia las rutas definitivas de la Web Application será conectada cuando dicha aplicación ingrese al alcance de implementación.

---

#### 5.2.1.2. Aspect Leaders and Collaborators

Para distribuir el trabajo del Sprint se definieron responsables para las principales áreas del Landing Page, manteniendo la posibilidad de colaboración y revisión cruzada entre todos los integrantes.

| **Team Member**                      | **GitHub Username** | **Base, Hero & Navigation** | **Benefits & Segments** | **Plans** | **About & Team** | **FAQ, Legal & Integration** |
| ------------------------------------ | ------------------- | :-------------------------: | :---------------------: | :-------: | :--------------: | :--------------------------: |
| Espinoza Lopez, Paul Alejandro Angel | `R3memo`            |              C              |          **L**          |     C     |        C         |              C               |
| Navarro Chang, Alicia Avril          | `Alice-keys`        |            **L**            |            C            |     C     |        C         |            **L**             |
| Roque Tello, Jack Eddie              | `UPC-Skylar`        |              C              |            C            |     C     |      **L**       |              C               |
| Videla Ventura, Jorge Joseph         | `JorgeVidVen`       |              C              |            C            |     C     |        C         |              C               |
| Yanac Flores, Gabriel Stefano        | `u20241d945`        |              C              |            C            |   **L**   |        C         |              C               |

**L:** Leader · **C:** Collaborator

La matriz debe mantenerse coherente con las tarjetas de Trello, el Sprint Backlog y las evidencias de commits del equipo.

---

#### 5.2.1.3. Sprint Backlog 1

El Sprint Backlog 1 reúne las tareas necesarias para cumplir las User Stories US01–US04 y publicar la primera versión del Landing Page.

**Trello Board:** [https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026](https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026)

![Sprint 1 Trello](assets/images/others/Trello-Sprint-1.png)

_Figura 14. Sprint 1 Board de Vitalita en Trello._

| **Story ID** | **Story Title**                           | **Task ID** | **Task Title**                    | **Task Description**                                                                                | **Estimation (Hours)** | **Assigned To** | **Status** |
| ------------ | ----------------------------------------- | ----------- | --------------------------------- | --------------------------------------------------------------------------------------------------- | ---------------------: | --------------- | ---------- |
| US01         | Conocer la propuesta de valor de Vitalita | T01         | Base structure, Navbar & Hero     | Implementar la estructura base, navegación y Hero del Landing Page.                                 |                      3 | `Alice-keys`    | Done       |
| US01         | Conocer la propuesta de valor de Vitalita | T02         | Benefits & Target Segments        | Presentar los beneficios de Vitalita para cuidadoras, enfermeras y familiares.                      |                      2 | `R3memo`        | Done       |
| US02         | Consultar las funcionalidades principales | T03         | Caregiver & Family Features       | Implementar las funcionalidades principales dirigidas a ambos segmentos.                            |                      2 | `R3memo`        | Done       |
| US03         | Consultar los planes del servicio         | T04         | Pricing & Plans                   | Implementar los planes disponibles, métodos de pago mostrados y carrusel de precios.                |                      3 | `u20241d945`    | Done       |
| US04         | Acceder a la experiencia web de Vitalita  | T05         | Login & Registration CTAs         | Implementar los llamados a la acción para login y registro desde el Landing Page.                   |                      1 | `Alice-keys`    | Done       |
| US01-US04    | Landing Page supporting content           | T06         | About & Team                      | Implementar la presentación de Vitalita, Mobvite y los miembros del equipo.                         |                      2 | `UPC-Skylar`    | Done       |
| US01-US04    | Landing Page supporting content           | T07         | FAQ, Footer & Legal Pages         | Implementar FAQ, footer, términos y página de privacidad.                                           |                      3 | `Alice-keys`    | Done       |
| US01-US04    | Landing Page quality                      | T08         | Responsive & Interactive Behavior | Implementar menú móvil, comportamiento responsive, navegación, carruseles y elementos interactivos. |                      2 | `Alice-keys`    | Done       |
| US01-US04    | Landing Page quality                      | T09         | Language Toggle & Accessibility   | Incorporar selector de idioma, HTML semántico y atributos ARIA básicos.                             |                      2 | `Alice-keys`    | Done       |
| US01-US04    | Landing Page deployment                   | T10         | GitHub Pages Deployment           | Publicar y validar el Landing Page mediante GitHub Pages.                                           |                      1 | Team            | Done       |

Las cuatro User Stories comprometidas para el Sprint 1 se consideran completadas dentro del alcance definido para la primera versión del Landing Page.

---

#### 5.2.1.4. Development Evidence for Sprint Review

Durante el Sprint 1 se realizaron commits relacionados con la estructura base, navegación, funcionalidades, segmentos objetivo, planes, presentación del equipo, contenido legal e integración final del Landing Page.

**Landing Page Repository:** [https://github.com/Mobvite/langing-page](https://github.com/Mobvite/langing-page)

| **Repository**         | **Branch** | **Commit Id** | **Commit Message**                                                           | **Committed on (Date)** |
| ---------------------- | ---------- | ------------- | ---------------------------------------------------------------------------- | ----------------------- |
| `Mobvite/langing-page` | `main`     | `a36e5c9`     | `chore: initialize project structure and README`                             | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `2b4d19a`     | `feat: add index.html base scaffold (head, navbar, hero, section anchors)`   | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `63eb48e`     | `feat: add base behavior (mobile menu, scrollspy, language toggle, CTAs)`    | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `f31b9d1`     | `feat: add benefits, caregivers, and families sections to index.html`        | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `6018aff`     | `feat: add benefits, caregivers, and families sections styles to styles.css` | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `a21dbd0`     | `feat: Add pricing section with plans and payment methods`                   | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `a4a3868`     | `feat: Add pricing section styles to styles.css`                             | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `ee198d7`     | `feat: Add pricing carousel functionality with navigation`                   | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `72901fb`     | `feat: add about team section`                                               | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `b0a7827`     | `chore: add members photos`                                                  | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `b0790a0`     | `feat: add terms and privacy pages`                                          | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `6964cc2`     | `feat: add faq and footer styles, image and carousel animations`             | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `de59f89`     | `feat: add faq accordion and pricing and team carousels`                     | 2026-09-18              |
| `Mobvite/langing-page` | `main`     | `b44a88c`     | `feat: add real images, faq and footer, fix asset paths`                     | 2026-09-18              |

![Development Evidence - Commits](assets/images/others/commits.png)

_Figura 15. Historial de commits del Landing Page durante Sprint 1._

---

#### 5.2.1.5. Execution Evidence for Sprint Review

Durante Sprint 1 se obtuvo una primera versión navegable y responsive del Landing Page de Vitalita.

**Deployed Landing Page:** [https://mobvite.github.io/langing-page/](https://mobvite.github.io/langing-page/)

La versión desarrollada presenta la propuesta de valor de Vitalita, los beneficios de la solución, las funcionalidades para cuidadoras y familiares, los planes disponibles, la información de la startup y distintos elementos de navegación e interacción.

Entre las funcionalidades y secciones implementadas se encuentran:

- Navbar y Hero.
- Propuesta de valor.
- Comparación de beneficios.
- Sección para enfermeras y cuidadoras.
- Sección para familiares.
- Planes y precios.
- Carrusel de planes.
- Presentación de Vitalita y Mobvite.
- Presentación de integrantes.
- Testimonios.
- FAQ.
- Footer.
- Términos y privacidad.
- Menú responsive.
- Selector de idioma.
- CTA de registro e inicio de sesión.
- Elementos básicos de accesibilidad.

![Landing Page Evidence 1](assets/images/others/lpevidencia1.png)

_Figura 16. Evidencia de ejecución del Landing Page - vista 1._

![Landing Page Evidence 2](assets/images/others/lpevidencia2.png)

_Figura 17. Evidencia de ejecución del Landing Page - vista 2._

![Landing Page Evidence 3](assets/images/others/lpevidencia3.png)

_Figura 18. Evidencia de ejecución del Landing Page - vista 3._

![Landing Page Evidence 4](assets/images/others/lpevidencia4.png)

_Figura 19. Evidencia de ejecución del Landing Page - vista 4._

![Landing Page Evidence 5](assets/images/others/lpevidencia5.png)

_Figura 20. Evidencia de ejecución del Landing Page - vista 5._

---

#### 5.2.1.6. Services Documentation Evidence for Sprint Review

Durante Sprint 1 no se desarrollaron Web Services ni endpoints REST debido a que el alcance de implementación de AV1 se concentró en la primera versión del Landing Page.

Por esta razón, todavía no existen servicios que requieran documentación mediante OpenAPI/Swagger.

La documentación de Web Services será incorporada cuando **Vitalita API** ingrese al alcance de implementación, incluyendo:

- endpoints disponibles;
- verbos HTTP;
- parámetros;
- schemas;
- ejemplos de requests;
- ejemplos de responses;
- códigos de estado;
- evidencia de OpenAPI/Swagger desplegado.

**Sprint 1 Status:** `Not Applicable - Web Services are outside the implementation scope of Sprint 1.`

---

#### 5.2.1.7. Software Deployment Evidence for Sprint Review

La primera versión del Landing Page fue desplegada mediante **GitHub Pages**.

**Platform:** GitHub Pages

**Repository:** [https://github.com/Mobvite/langing-page](https://github.com/Mobvite/langing-page)

**Deployment URL:** [https://mobvite.github.io/langing-page/](https://mobvite.github.io/langing-page/)

El deployment permite acceder públicamente al incremento desarrollado durante Sprint 1 y validar su ejecución fuera del entorno local.

![GitHub Pages Deployment Evidence](assets/images/others/github-pages.png)

_Figura 21. Evidencia de configuración y despliegue mediante GitHub Pages._

El procedimiento de despliegue aplicado fue:

1. Integrar la versión aprobada en el repositorio.
2. Configurar GitHub Pages.
3. Seleccionar la fuente de publicación.
4. Publicar el sitio.
5. Acceder a la URL pública generada.
6. Validar imágenes, hojas de estilo y scripts.
7. Verificar navegación y comportamiento responsive.

---

#### 5.2.1.8. Team Collaboration Insights during Sprint

Durante Sprint 1 el equipo utilizó GitHub y Trello para distribuir, implementar e integrar las tareas correspondientes al Landing Page.

El historial del repositorio evidencia contribuciones relacionadas con estructura, contenido, estilos, interacción, planes, presentación del equipo y recursos visuales.

| **Team Member**                      | **GitHub Username / Author** | **Principal evidence during Sprint 1**                                                                                                     |
| ------------------------------------ | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Espinoza Lopez, Paul Alejandro Angel | `R3memo`                     | Implementación y estilos de las secciones Benefits, Caregivers y Families.                                                                 |
| Navarro Chang, Alicia Avril          | `Alice-keys` / `avril`       | Estructura inicial, Hero, navegación, comportamiento responsive, selector de idioma, FAQ, footer, páginas legales, imágenes e integración. |
| Roque Tello, Jack Eddie              | `UPC-Skylar`                 | Sección About/Team y fotografías de los integrantes.                                                                                       |
| Videla Ventura, Jorge Joseph         | `JorgeVidVen`                | Participación y colaboración en las actividades del Sprint según la asignación del equipo y el tablero de Trello.                          |
| Yanac Flores, Gabriel Stefano        | `u20241d945`                 | Implementación de la sección Pricing, estilos y comportamiento del carrusel de planes.                                                     |

##### Landing Page Collaboration

![Landing Page Contributors](assets/images/others/contributors.png)

_Figura 22. Contributors del repositorio del Landing Page._

##### Project Report Collaboration

![Project Report Contributors](assets/images/others/contributors1.png)

_Figura 23. Contributors del repositorio de documentación Vitalita-Report._

##### Commit Activity

![Sprint 1 Commit Activity](assets/images/others/commits.png)

_Figura 24. Actividad de commits registrada durante Sprint 1._

##### Trello Collaboration

![Sprint 1 Trello](assets/images/others/Trello-Sprint-1.png)

_Figura 25. Tablero utilizado para el seguimiento colaborativo de Sprint 1._

Las evidencias anteriores permiten contrastar la participación registrada en GitHub con las tareas planificadas en Trello y con la distribución presentada en la matriz de Aspect Leaders and Collaborators.

---

### 5.2.2. Sprint 2

El Sprint 2 comprendió la implementación de la primera versión funcional de las Frontend Web Applications de Vitalita. El trabajo integró autenticación por roles, gestión de perfiles, seguimiento clínico, evidencias médicas, panel familiar, planificación del cuidado y suscripciones sobre una API simulada con JSON Server.

#### 5.2.2.1. Sprint Planning 2

| **Campo**                  | **Detalle**                                                                                                                                                                                                    |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sprint                     | Sprint 2                                                                                                                                                                                                       |
| Período                    | 29/09/2026 al 05/10/2026                                                                                                                                                                                       |
| Participantes              | Paul Espinoza, Alicia Navarro, Jack Roque, Jorge Videla y Gabriel Yanac                                                                                                                                        |
| Objetivo                   | Implementar la primera versión integrada de la aplicación web para cuidadoras y familiares, con persistencia simulada mediante JSON Server.                                                                    |
| Historias comprometidas    | 32 User Stories                                                                                                                                                                                                |
| Story Points comprometidos | 113 SP                                                                                                                                                                                                         |
| Story Points completados   | 113 SP                                                                                                                                                                                                         |
| Velocidad del Sprint       | 113 SP                                                                                                                                                                                                         |
| Resultado de la revisión   | Las historias comprometidas quedaron integradas en el repositorio y fueron validadas localmente mediante los flujos principales de cuidadora y familiar.                                                       |
| Retrospectiva              | La separación por bounded contexts facilitó la integración. Como mejora, el equipo debe registrar desde el inicio el tablero, las horas y la trazabilidad individual para evitar reconstrucciones posteriores. |

El alcance se obtuvo a partir de las posiciones 5 a 36 del Product Backlog. Estas 32 historias suman 113 SP; por ello, esa cifra se utiliza como velocidad verificable del Sprint.

#### 5.2.2.2. Aspect Leaders and Collaborators

Para distribuir el trabajo se asignó un área funcional principal a cada integrante. La matriz representa responsabilidades acordadas para el Sprint y no sustituye la autoría registrada por Git.

| **Team Member**                      | **GitHub Username** | **IAM & Shared Experience** | **Profiles & Family Access** | **Monitoring & Clinical Records** | **Assets, Dashboard & Emergency** | **Planning, Subscriptions & Integration** |
| ------------------------------------ | ------------------- | :-------------------------: | :--------------------------: | :-------------------------------: | :-------------------------------: | :---------------------------------------: |
| Espinoza Lopez, Paul Alejandro Angel | R3memo              |              C              |              C               |               **L**               |                 C                 |                     C                     |
| Navarro Chang, Alicia Avril          | Alice-keys          |            **L**            |              C               |                 C                 |                 C                 |                     C                     |
| Roque Tello, Jack Eddie              | UPC-Skylar          |              C              |              C               |                 C                 |                 C                 |                   **L**                   |
| Videla Ventura, Jorge Joseph         | JorgeVidVen         |              C              |            **L**             |                 C                 |                 C                 |                     C                     |
| Yanac Flores, Gabriel Stefano        | u20241d945          |              C              |              C               |                 C                 |               **L**               |                     C                     |

**L:** Leader / **C:** Collaborator

#### 5.2.2.3. Sprint Backlog 2

**Trello Board:** [https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026](https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026)

![Sprint 2 Trello](assets/images/others/Trello-Sprint-2.png)

| **Story ID** | **Story Title**                                             | **Task ID** | **Task Title**                                                             |  **SP** | **Hours**         | **Assigned Area Leader** | **Status**  |
| ------------ | ----------------------------------------------------------- | ----------- | -------------------------------------------------------------------------- | ------: | ----------------- | ------------------------ | ----------- |
| US39         | Cambiar el idioma del sitio                                 | T11         | Implementar internacionalización en español e inglés                       |       1 | No registrado     | Alicia Navarro           | Done        |
| US40         | Consultar los términos y condiciones                        | T12         | Integrar enlaces legales consistentes en la aplicación                     |       1 | No registrado     | Alicia Navarro           | Done        |
| US07         | Registrar un adulto mayor                                   | T13         | Implementar formulario y registro de adultos mayores                       |       5 | No registrado     | Jorge Videla             | Done        |
| US13         | Registrar un reporte diario                                 | T14         | Implementar reporte diario y línea de tiempo                               |       3 | No registrado     | Paul Espinoza            | Done        |
| US14         | Registrar signos vitales                                    | T15         | Implementar formulario y resumen de signos vitales                         |       3 | No registrado     | Paul Espinoza            | Done        |
| US15         | Registrar la administración de medicamentos                 | T16         | Implementar medicación y registro de dosis                                 |       5 | No registrado     | Paul Espinoza            | Done        |
| US16         | Registrar una cita médica                                   | T17         | Implementar registro de citas médicas                                      |       3 | No registrado     | Paul Espinoza            | Done        |
| US17         | Registrar el resultado de una cita médica                   | T18         | Incorporar resultados y observaciones de citas                             |       3 | No registrado     | Paul Espinoza            | Done        |
| US18         | Registrar un examen médico                                  | T19         | Implementar registro y consulta de exámenes                                |       3 | No registrado     | Paul Espinoza            | Done        |
| US19         | Adjuntar evidencia fotográfica de un examen                 | T20         | Integrar evidencias clínicas y almacenamiento de archivos                  |       5 | No registrado     | Gabriel Yanac            | Done        |
| US11         | Invitar a un familiar autorizado                            | T21         | Implementar invitación y asociación de familiares                          |       5 | No registrado     | Jorge Videla             | Done        |
| US31         | Crear cuenta de familiar mediante invitación                | T22         | Implementar registro mediante código de invitación                         |       3 | No registrado     | Alicia Navarro           | Done        |
| US22         | Consultar el panel familiar de solo lectura                 | T23         | Implementar dashboard familiar sin edición                                 |       5 | No registrado     | Gabriel Yanac            | Done        |
| US23         | Consultar el historial centralizado del adulto mayor        | T24         | Integrar historial clínico y de cuidados                                   |       5 | No registrado     | Gabriel Yanac            | Done        |
| US26         | Consultar el resumen de emergencia                          | T25         | Implementar resumen clínico de emergencia                                  |       3 | No registrado     | Gabriel Yanac            | Done        |
| US37         | Exportar el resumen de emergencia en PDF                    | T26         | Generar documento PDF para atención de emergencia                          |       3 | No registrado     | Gabriel Yanac            | Done        |
| US33         | Consultar el calendario de actividades                      | T27         | Implementar calendario integrado del cuidado                               |       3 | No registrado     | Jack Roque               | Done        |
| US25         | Recibir recordatorios automáticos de actividades pendientes | T28         | Implementar reglas y panel de recordatorios                                |       5 | No registrado     | Jack Roque               | Done        |
| US34         | Crear un recordatorio personalizado                         | T29         | Implementar formulario y validación de recordatorios                       |       2 | No registrado     | Jack Roque               | Done        |
| US24         | Recibir notificaciones ante actualizaciones relevantes      | T30         | Integrar notificaciones para familiares autorizados                        |       5 | No registrado     | Jack Roque               | Done        |
| US20         | Registrar terapias y actividades de cuidado                 | T31         | Incorporar actividades al seguimiento del paciente                         |       3 | No registrado     | Paul Espinoza            | Done        |
| US36         | Filtrar el historial del adulto mayor                       | T32         | Implementar filtros por tipo, fecha y palabra clave                        |       3 | No registrado     | Gabriel Yanac            | Done        |
| US08         | Consultar el perfil de un adulto mayor                      | T33         | Implementar consulta y selección del paciente                              |       2 | No registrado     | Jorge Videla             | Done        |
| US09         | Actualizar los datos básicos del adulto mayor               | T34         | Implementar edición validada del perfil                                    |       3 | No registrado     | Jorge Videla             | Done        |
| US32         | Gestionar los familiares autorizados                        | T35         | Implementar consulta y revocación de accesos                               |       3 | No registrado     | Jorge Videla             | Done        |
| US35         | Actualizar mi perfil profesional                            | T36         | Implementar perfil profesional de la cuidadora                             |       2 | No registrado     | Jorge Videla             | Done        |
| US10         | Gestionar múltiples adultos mayores                         | T37         | Implementar selector y contexto independiente por paciente                 |       5 | No registrado     | Jorge Videla             | Done        |
| US28         | Seleccionar un plan de suscripción                          | T38         | Implementar selección de planes y capacidades                              |       3 | No registrado     | Jack Roque               | Done        |
| US29         | Pagar la suscripción mediante la pasarela                   | T39         | Integrar flujo simulado de pago con Culqi                                  |       5 | No registrado     | Jack Roque               | Done        |
| US38         | Consultar el estado de mi suscripción y pagos               | T40         | Implementar consulta de plan y pagos                                       |       3 | No registrado     | Jack Roque               | Done        |
| US05         | Registrar una cuenta de cuidadora o enfermera               | T41         | Implementar registro de cuidadora y creación de perfil                     |       5 | No registrado     | Alicia Navarro           | Done        |
| US06         | Iniciar sesión con permisos según el rol                    | T42         | Implementar autenticación, sesión y autorización por rol                   |       5 | No registrado     | Alicia Navarro           | Done        |
| US04         | Acceder a la experiencia web desde cada segmento            | T43         | Conectar los call-to-action del Landing Page con la Web Application        |       2 | No registrado     | Alicia Navarro           | Done        |
| US02         | Consultar las funcionalidades principales                   | T44         | Incorporar galería de capturas del producto en el Landing Page             |       2 | No registrado     | Alicia Navarro           | Done        |
| US03         | Consultar los planes del servicio                           | T45         | Alinear los planes del Landing Page con los de la Web Application          |       2 | No registrado     | Alicia Navarro           | Done        |
| US01         | Conocer la propuesta de valor de Vitalita                   | T46         | Completar el contenido de preguntas frecuentes del Landing Page            |       1 | No registrado     | Alicia Navarro           | Done        |
| US40         | Consultar los términos y condiciones                        | T47         | Corregir la navegación y los accesos del footer del Landing Page           |       1 | No registrado     | Alicia Navarro           | Done        |
| US39         | Cambiar el idioma del sitio                                 | T48         | Completar la internacionalización y fijar inglés por defecto en el Landing |       2 | No registrado     | Alicia Navarro           | Done        |
| **Total**    |                                                             |             |                                                                            | **123** | **No registrado** |                          | **38 Done** |

#### 5.2.2.4. Development Evidence for Sprint Review

La tabla reúne commits representativos y verificables de los repositorios [vitalita-frontend](https://github.com/Mobvite/vitalita-frontend) y [langing-page](https://github.com/Mobvite/langing-page). La columna Author conserva la identidad registrada por Git.

| **Repository**    | **Branch**                             | **Commit**                                                                                              | **Message**                                                                                                                                                                                                                                                                                              | **Author** | **Date**   | **Related Stories**          |
| ----------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ---------- | ---------------------------- |
| vitalita-frontend | feature/project-setup                  | [012823b](https://github.com/Mobvite/vitalita-frontend/commit/012823ba6290e14a0933f56b93cf682dd005273a) | chore: initialize vue3 frontend with vite                                                                                                                                                                                                                                                                | UPC-Skylar | 29/09/2026 | Technical foundation         |
| vitalita-frontend | feature/fake-api-server                | [0c9106c](https://github.com/Mobvite/vitalita-frontend/commit/0c9106cefefbf1c807180861089bd47ed1906eb1) | feat(server): add json-server routes and start script                                                                                                                                                                                                                                                    | UPC-Skylar | 29/09/2026 | All data-backed stories      |
| vitalita-frontend | feature/shared-layout                  | [e9ebf73](https://github.com/Mobvite/vitalita-frontend/commit/e9ebf738b3863a8572da8d1ca0ee29444374f5e4) | feat(shared): add side navigation and layout                                                                                                                                                                                                                                                             | UPC-Skylar | 29/09/2026 | US06–US40                    |
| vitalita-frontend | feature/iam-sign-in                    | [1f102b7](https://github.com/Mobvite/vitalita-frontend/commit/1f102b7d9b27d775cc4da1075d31cf16c0cad101) | feat(iam): add sign-in view with role selection                                                                                                                                                                                                                                                          | UPC-Skylar | 29/09/2026 | US06                         |
| vitalita-frontend | feature/iam-family-sign-up             | [4576243](https://github.com/Mobvite/vitalita-frontend/commit/457624314fb03106eabc4a20b69dd492a4542839) | feat(iam): add family sign-up with invitation code                                                                                                                                                                                                                                                       | UPC-Skylar | 29/09/2026 | US31                         |
| vitalita-frontend | feature/profiles-older-adults          | [5b80a44](https://github.com/Mobvite/vitalita-frontend/commit/5b80a446d273e2ab4be3f10e4ee9c43125003531) | feat(profiles): add older adult list and form views                                                                                                                                                                                                                                                      | UPC-Skylar | 29/09/2026 | US07–US10                    |
| vitalita-frontend | feature/profiles-family-access         | [85a6bff](https://github.com/Mobvite/vitalita-frontend/commit/85a6bffbce702080f27fcb7dbffa8752396945af) | feat(profiles): add family member invitation dialog and add family members list with access revocation                                                                                                                                                                                                   | UPC-Skylar | 29/09/2026 | US11, US32                   |
| vitalita-frontend | feature/profiles-caregiver-profile     | [adfca72](https://github.com/Mobvite/vitalita-frontend/commit/adfca72ff0af2d97cf5462332662d06e8eb84eca) | feat(profiles): add caregiver professional profile view                                                                                                                                                                                                                                                  | UPC-Skylar | 29/09/2026 | US35                         |
| vitalita-frontend | feature/monitoring-health-summary      | [878de7e](https://github.com/Mobvite/vitalita-frontend/commit/878de7e48c6477dea69d8760eee46b792e66a02d) | feat(monitoring): add appointment dialog, add clinical records view, add exam dialog, add daily report dialog, add patient notes view with timeline, add health summary view, open health summary as caregiver home, add medication schedule with dose registration, add vital signs registration dialog | UPC-Skylar | 30/09/2026 | US13–US18, US20              |
| vitalita-frontend | feature/asset-management-evidences     | [e84565f](https://github.com/Mobvite/vitalita-frontend/commit/e84565faddc422068bbddb7bf28fc5371f8c2d67) | feat(asset-management): add asset api and assembler, add cloudinary file storage adapter, add asset management store, add evidence dialog with drag and drop, show exam evidences in clinical records                                                                                                    | UPC-Skylar | 30/09/2026 | US19                         |
| vitalita-frontend | fix/latest-feature-integration         | [873f14a](https://github.com/Mobvite/vitalita-frontend/commit/873f14a690f1702ff573c2efb4c833fb953f5ff1) | feat(asset-management and dashboard): add family dashboard read model, add dashboard store, add home view, add patient history view with filters, add role home redirect and history navigation, and for i18n add asset management and dashboard transaltions                                            | UPC-Skylar | 30/09/2026 | US22, US23, US26, US36, US37 |
| vitalita-frontend | feature/planning-calendar              | [f798b83](https://github.com/Mobvite/vitalita-frontend/commit/f798b83310ea6dbd39c970911c1121224c0f2287) | feat(planning): add planning routes, data composable and care calendar view                                                                                                                                                                                                                              | UPC-Skylar | 30/09/2026 | US33                         |
| vitalita-frontend | feature/planning-reminders             | [f7b0b12](https://github.com/Mobvite/vitalita-frontend/commit/f7b0b123768af5023eb405807c2c8e272db130de) | feat(planning): add reminder dialog and upcoming reminders panel                                                                                                                                                                                                                                         | UPC-Skylar | 30/09/2026 | US25, US34                   |
| vitalita-frontend | feature/planning-calendar              | [8434385](https://github.com/Mobvite/vitalita-frontend/commit/84343852e556d447b99fb38bc8cb5bb73a571a3a) | feat(planning): add notification bell, translations and family notifications                                                                                                                                                                                                                             | UPC-Skylar | 30/09/2026 | US24                         |
| vitalita-frontend | fix/planning-subscriptions-integration | [79a705a](https://github.com/Mobvite/vitalita-frontend/commit/79a705a718bfbe64449ec596660b01ff8085e79a) | feat: add suscriptions, i18n, document environment variables, add culqi simulated payment gateway, add subscribe and payment history to the store, add payments endopoints and assembler                                                                                                                 | UPC-Skylar | 30/09/2026 | US28, US29, US38             |
| vitalita-frontend | feature/app-configuration              | [20d03ae](https://github.com/Mobvite/vitalita-frontend/commit/20d03ae20376a0de0f64531b25cfe9c03dcec3ff) | feat(i18n): add i18n setup with english and spanish locales                                                                                                                                                                                                                                              | UPC-Skylar | 29/09/2026 | US39                         |
| vitalita-frontend | feature/shared-layout                  | [9d66df1](https://github.com/Mobvite/vitalita-frontend/commit/9d66df127c0c768a0a926c8284629786e8b5af0c) | feat(shared): add header and footer                                                                                                                                                                                                                                                                      | UPC-Skylar | 29/09/2026 | US40                         |
| vitalita-frontend | fix/iam-session-inactivity-timeout     | [6430154](https://github.com/Mobvite/vitalita-frontend/commit/643015421b04110cfd7e6e5e70832cb574828563) | fix(iam): expire sessions after 30 minutes of inactivity                                                                                                                                                                                                                                                 | UPC-Skylar | 05/10/2026 | US06                         |
| langing-page      | feature/landing-course-requirements    | [06d27f6](https://github.com/Mobvite/langing-page/commit/06d27f6f7fb2b8e176bad68a5eb5ee64a8f22ea5)      | fix(i18n): add missing translation attributes to all sections                                                                                                                                                                                                                                            | Alice-keys | 2026-10-05 | US39                         |
| langing-page      | feature/landing-course-requirements    | [5e1d990](https://github.com/Mobvite/langing-page/commit/5e1d990f8dde955f3230d9150b403949ec03a512)      | fix(footer): give placeholder links a real target                                                                                                                                                                                                                                                        | Alice-keys | 2026-10-05 | US40                         |
| langing-page      | feature/landing-course-requirements    | [f4a4d1c](https://github.com/Mobvite/langing-page/commit/f4a4d1c7b306d5852a92294df6c73c097a13188b)      | feat: add product overview and call-to-action sections                                                                                                                                                                                                                                                   | Alice-keys | 2026-10-05 | US01, US02                   |
| langing-page      | feature/landing-course-requirements    | [07f4e65](https://github.com/Mobvite/langing-page/commit/07f4e656764d832edc8fb8d07578839a80e01aec)      | fix(responsive): fix navbar wrapping and hero overflow                                                                                                                                                                                                                                                   | Alice-keys | 2026-10-05 | US01                         |
| langing-page      | feature/landing-course-requirements    | [98787fa](https://github.com/Mobvite/langing-page/commit/98787fa242eaf9b88b528e9133ce187dbb3a5395)      | feat(i18n): highlight active language and remember the choice                                                                                                                                                                                                                                            | Alice-keys | 2026-10-05 | US39                         |
| langing-page      | feature/landing-course-requirements    | [d3ac3ce](https://github.com/Mobvite/langing-page/commit/d3ac3ceee8190766d906ad60676146873c49130f)      | feat(legal): add bilingual terms and privacy policy content                                                                                                                                                                                                                                              | Alice-keys | 2026-10-05 | US40                         |
| langing-page      | feature/landing-course-requirements    | [4e2e02e](https://github.com/Mobvite/langing-page/commit/4e2e02e12a0314051ffe674384fd614c45d7f2b1)      | feat(cta): connect segment call-to-action to web application                                                                                                                                                                                                                                             | Alice-keys | 2026-10-07 | US04                         |
| langing-page      | feature/landing-course-requirements    | [39aaf79](https://github.com/Mobvite/langing-page/commit/39aaf797677130c0a07475b649f69e9210c3454a)      | fix(footer): point social media links to real profiles                                                                                                                                                                                                                                                   | Alice-keys | 2026-10-07 | US40                         |
| langing-page      | feature/landing-course-requirements    | [41f871b](https://github.com/Mobvite/langing-page/commit/41f871b4ca94369cd86b12039029d341f6dab606)      | fix(i18n): set english as default language                                                                                                                                                                                                                                                               | Alice-keys | 2026-10-07 | US39                         |
| langing-page      | feature/landing-course-requirements    | [e1b9b86](https://github.com/Mobvite/langing-page/commit/e1b9b8612db461d24c3e4862ed02b9a369ecfcd1)      | feat(product): add application screenshots gallery                                                                                                                                                                                                                                                       | Alice-keys | 2026-10-07 | US02                         |
| langing-page      | feature/visual-consistency             | [0f39675](https://github.com/Mobvite/langing-page/commit/0f396754e025439e0f63392630be2eea5ce43b76)      | style(theme): align landing palette with web application tokens                                                                                                                                                                                                                                          | Alice-keys | 2026-10-07 | US01                         |
| langing-page      | feature/visual-consistency             | [b1ff4fd](https://github.com/Mobvite/langing-page/commit/b1ff4fd3620b6cdb110fc52e9326fd0156773898)      | fix(hero): redesign floating badges for readability                                                                                                                                                                                                                                                      | Alice-keys | 2026-10-07 | US01                         |
| langing-page      | feature/visual-consistency             | [bc7ae33](https://github.com/Mobvite/langing-page/commit/bc7ae33eedc23310fa059c50bc7160b7295a5e07)      | style(team): enlarge member photos and add full-bleed carousel                                                                                                                                                                                                                                           | Alice-keys | 2026-10-07 | US01                         |
| langing-page      | feature/visual-consistency             | [06f30f4](https://github.com/Mobvite/langing-page/commit/06f30f449d1be445f8abee53d5bc7dcab59c30c4)      | feat(product): replace gallery placeholders with real app screenshots                                                                                                                                                                                                                                    | Alice-keys | 2026-10-07 | US02                         |
| langing-page      | feature/light-theme-3d-hero            | [42abf4d](https://github.com/Mobvite/langing-page/commit/42abf4d25d4e41fab2703e56275187a2c04ca77a)      | style(theme): migrate landing to light theme aligned with web app                                                                                                                                                                                                                                        | Alice-keys | 2026-10-07 | US01                         |
| langing-page      | feature/light-theme-3d-hero            | [bc23528](https://github.com/Mobvite/langing-page/commit/bc235283f9e769eae123cc734d9a0a7be61a78da)      | feat(hero): add three.js animated 3d scene                                                                                                                                                                                                                                                               | Alice-keys | 2026-10-07 | US01                         |
| langing-page      | feature/pricing-alignment              | [709b1e2](https://github.com/Mobvite/langing-page/commit/709b1e20868484eac06a5673e0304c9bfccd9487)      | fix(content): replace faq and pricing placeholders with real content                                                                                                                                                                                                                                     | Alice-keys | 2026-10-07 | US01, US03                   |
| langing-page      | feature/pricing-alignment              | [b067825](https://github.com/Mobvite/langing-page/commit/b067825cb9673857793553d769cdb250a11730d5)      | fix(pricing): align landing plans with web application                                                                                                                                                                                                                                                   | Alice-keys | 2026-10-07 | US03                         |

Nota: los commits registrados bajo las identidades `UPC-Skylar` y `Jack Tello` corresponden a Jack Eddie Roque Tello, y los registrados bajo `Alice-keys` corresponden a Alicia Avril Navarro Chang.

#### 5.2.2.5. Execution Evidence for Sprint Review

Las siguientes capturas corresponden a los dos productos desplegados durante este Sprint: la Web Application, publicada en Render y consumiendo la API provisional también desplegada, y el Landing Page, publicado en GitHub Pages. En conjunto demuestran los principales flujos de cuidadora y familiar, junto con las correcciones aplicadas al Landing Page.

##### Authentication and Role Access

![Vitalita sign-in](assets/images/sprint-02/sign-in.png)

_Figura 26. Inicio de sesión con selección de rol, evidencia de US06._

##### Caregiver Health Summary

![Caregiver health summary](assets/images/sprint-02/caregiver-health-summary.png)

_Figura 27. Resumen de salud del paciente con signos vitales, medicación, actividad y recordatorios; evidencia de US14, US15 y US25._

##### Daily Monitoring

![Patient notes](assets/images/sprint-02/patient-notes.png)

_Figura 28. Registro diario y línea de tiempo de cuidados; evidencia de US13, US15 y US20._

![Clinical records](assets/images/sprint-02/clinical-records.png)

_Figura 29. Registro de citas, exámenes y evidencias clínicas; evidencia de US16, US17, US18 y US19._

![Patient history](assets/images/sprint-02/patient-history.png)

_Figura 30. Historial centralizado con filtros de búsqueda; evidencia de US23 y US36._

##### Care Planning

![Care calendar and reminders](assets/images/sprint-02/care-calendar-reminders.png)

_Figura 31. Calendario de cuidado y recordatorios; evidencia de US25, US33 y US34._

##### Profiles and Family Access

![Caregiver family members](assets/images/sprint-02/caregiver-family-members.png)

_Figura 32. Gestión de familiares autorizados; evidencia de US11 y US32._

![Caregiver professional profile](assets/images/sprint-02/caregiver-profile.png)

_Figura 33. Perfil profesional de la cuidadora; evidencia de US35._

##### Subscription Management

![Subscription status](assets/images/sprint-02/subscription-status.png)

_Figura 34. Estado de la suscripción y registro de pagos; evidencia de US28 y US38._

##### Emergency Information

![Emergency summary](assets/images/sprint-02/emergency-summary.png)

_Figura 35. Resumen de emergencia con exportación a PDF; evidencia de US26 y US37._

##### Family Experience

![Family dashboard](assets/images/sprint-02/family-dashboard.png)

_Figura 36. Panel familiar de solo lectura; evidencia de US22._

![Caregiver information for family](assets/images/sprint-02/family-caregiver-profile.png)

_Figura 37. Visualización familiar de la información profesional de la cuidadora._

Las historias que no poseen una captura exclusiva se respaldan mediante la evidencia de desarrollo y la integración observada en estos recorridos.

##### Landing Page

![Landing Page hero](assets/images/sprint-02/landing1.jpeg)

_Figura 38. Sección principal del Landing Page con la propuesta de valor y los call-to-action diferenciados por segmento objetivo; evidencia de US01 y US04._

![Landing Page propósito de la plataforma](assets/images/sprint-02/landing2.jpeg)

_Figura 39. Explicación del propósito de la plataforma dirigida al visitante; evidencia de US01._

![Landing Page galería de producto](assets/images/sprint-02/landing3.jpeg)

_Figura 40. Galería de capturas de la Web Application incorporada al Landing Page; evidencia de US02._

![Landing Page beneficios](assets/images/sprint-02/landing4.jpeg)

_Figura 41. Beneficios de la solución frente al registro en papel, derivados de los hallazgos del proceso de needfinding; evidencia de US01._

![Landing Page segmento de cuidadoras](assets/images/sprint-02/landing5.jpeg)

_Figura 42. Sección dirigida a enfermeras y cuidadoras, con call-to-action hacia el registro de cuenta profesional de la Web Application; evidencia de US04._

![Landing Page segmento de familiares](assets/images/sprint-02/landing6.jpeg)

_Figura 43. Sección dirigida a familias, con call-to-action hacia el acceso por invitación de la Web Application; evidencia de US04._

![Landing Page planes](assets/images/sprint-02/landing7.jpeg)

_Figura 44. Planes Freemium, Pro y Agencia del Landing Page, alineados con los de la Web Application; evidencia de US03._

![Landing Page sobre Vitalita](assets/images/sprint-02/landing8.jpeg)

_Figura 45. Presentación de la startup y de los integrantes del equipo; evidencia de US01._

![Landing Page preguntas frecuentes](assets/images/sprint-02/landing9.jpeg)

_Figura 46. Contenido de preguntas frecuentes sobre planes, vinculación familiar y controles de acceso a la información del adulto mayor; evidencia de US01._

![Landing Page llamado a la acción final](assets/images/sprint-02/landing10.jpeg)

_Figura 47. Llamado a la acción de cierre con redirección a la Web Application; evidencia de US04._

![Landing Page footer](assets/images/sprint-02/landing11.jpeg)

_Figura 48. Footer con navegación corregida, accesos a redes sociales, información de contacto y enlaces a términos y política de privacidad; evidencia de US40._

#### 5.2.2.6. Services Documentation Evidence for Sprint Review

La primera versión utiliza JSON Server como API provisional. Durante la validación local, el servicio respondió correctamente con la siguiente URL base:

**Local base URL:** http://localhost:3000/api/v1

| **Resource**               | **Endpoint**                | **Supported Operations** | **Purpose**                                |
| -------------------------- | --------------------------- | ------------------------ | ------------------------------------------ |
| Users                      | /users                      | GET, POST, PATCH         | Cuentas y autenticación simulada           |
| Caregiver profiles         | /caregiver-profiles         | GET, POST, PATCH         | Perfil profesional de cuidadoras           |
| Family member profiles     | /family-member-profiles     | GET, POST, PATCH         | Perfiles de familiares                     |
| Older adults               | /older-adults               | GET, POST, PATCH, DELETE | Gestión de adultos mayores                 |
| Family access              | /family-access              | GET, POST, PATCH, DELETE | Invitaciones y accesos familiares          |
| Daily reports              | /daily-reports              | GET, POST, PATCH         | Seguimiento diario                         |
| Vital signs                | /vital-signs                | GET, POST                | Controles de signos vitales                |
| Medications                | /medications                | GET, POST, PATCH         | Medicación planificada                     |
| Medication administrations | /medication-administrations | GET, POST                | Registro de dosis                          |
| Medical appointments       | /medical-appointments       | GET, POST, PATCH         | Citas y resultados                         |
| Medical exams              | /medical-exams              | GET, POST, PATCH         | Exámenes médicos                           |
| Care activities            | /care-activities            | GET, POST, PATCH         | Terapias y actividades                     |
| Clinical assets            | /clinical-assets            | GET, POST, PATCH         | Recursos clínicos                          |
| Exam evidences             | /exam-evidences             | GET, POST, DELETE        | Evidencias adjuntas                        |
| Emergency reports          | /emergency-reports          | GET, POST, PATCH         | Resumen de emergencia                      |
| Reminders                  | /reminders                  | GET, POST, PATCH, DELETE | Recordatorios automáticos y personalizados |
| Notifications              | /notifications              | GET, POST, PATCH         | Notificaciones relevantes                  |
| Plans                      | /plans                      | GET                      | Planes disponibles                         |
| Subscriptions              | /subscriptions              | GET, POST, PATCH         | Estado de suscripción                      |
| Payments                   | /payments                   | GET, POST                | Historial de pagos                         |

Ejemplo verificado durante la revisión:

**GET** http://localhost:3000/api/v1/older-adults

![JSON Server older adults response](assets/images/sprint-02/json-server-older-adults.png)

_Figura 49. Respuesta HTTP 200 del recurso older-adults en el JSON Server local._

#### 5.2.2.7. Software Deployment Evidence for Sprint Review

Durante el Sprint 2 se incorporaron al entorno de operación los componentes necesarios para que la Web Application funcione de forma pública e independiente del entorno local. Se desplegó por primera vez la Web Application junto con la API provisional que la abastece, y se publicó una nueva versión del Landing Page con las correcciones documentadas en este Sprint. Los tres componentes se encuentran accesibles mediante internet.

**Web Application**

La Web Application se despliega desde el repositorio [vitalita-frontend](https://github.com/Mobvite/vitalita-frontend) hacia Render. El servicio ejecuta la construcción del proyecto Vue con Vite y publica el resultado como sitio estático. La configuración del entorno de producción se gestiona mediante variables de entorno, lo que permite que la aplicación apunte a la API desplegada sin modificar el código fuente.

URL desplegada: [https://vitalita-frontend.onrender.com](https://vitalita-frontend.onrender.com)

![Web Application desplegada](assets/images/sprint-02/frontend-deployment-sign-in.png)

_Figura 50. Web Application desplegada en Render, accesible desde su URL pública._

**API provisional**

Mientras la Vitalita API en ASP.NET Core no forma parte del alcance implementado, la Web Application consume una API provisional construida con JSON Server, desplegada también en Render. Esta decisión permite que la aplicación opere de forma autónoma en el entorno público, sin depender de que un servidor se ejecute en la máquina de algún integrante del equipo.

URL desplegada: [https://vitalita-fake-api.onrender.com/api/v1](https://vitalita-fake-api.onrender.com/api/v1)

![API provisional desplegada en Render](assets/images/sprint-02/json-server-render-older-adults.png)

_Figura 51. Respuesta de la API provisional desplegada en Render, consumida por la Web Application en producción._

**Landing Page**

El Landing Page se publica mediante GitHub Pages desde la rama `main` del repositorio [langing-page](https://github.com/Mobvite/langing-page). Cada integración a `main` dispara automáticamente la publicación del sitio, de modo que las correcciones de este Sprint se validaron directamente sobre el entorno público una vez integradas.

URL desplegada: [https://mobvite.github.io/langing-page/](https://mobvite.github.io/langing-page/)

![Despliegue del Landing Page](assets/images/sprint-02/landing1.jpeg)

_Figura 52. Publicación del Landing Page tras la integración de las correcciones del Sprint 2._

**Resumen de productos desplegados**

| Producto        | Plataforma   | Repositorio       | URL desplegada                                |
| --------------- | ------------ | ----------------- | --------------------------------------------- |
| Landing Page    | GitHub Pages | langing-page      | https://mobvite.github.io/langing-page/       |
| Web Application | Render       | vitalita-frontend | https://vitalita-frontend.onrender.com        |
| API provisional | Render       | vitalita-frontend | https://vitalita-fake-api.onrender.com/api/v1 |

#### 5.2.2.8. Team Collaboration Insights during Sprint

La colaboración se organizó por áreas funcionales para cubrir el alcance completo del frontend. La tabla documenta responsabilidades y aportes acordados; no presenta métricas individuales de commits.

| **Team Member** | **Principal Responsibility**          | **Collaboration during Sprint 2**                                                                                    |
| --------------- | ------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Paul Espinoza   | Monitoring & Clinical Records         | Definición y validación de reportes diarios, signos vitales, medicación, citas, exámenes y actividades de cuidado.   |
| Alicia Navarro  | IAM & Shared Experience               | Definición de acceso por roles, registro, internacionalización y consistencia de navegación y contenido legal.       |
| Jack Roque      | Planning, Subscriptions & Integration | Coordinación de calendario, recordatorios, notificaciones, suscripciones e integración transversal de la aplicación. |
| Jorge Videla    | Profiles & Family Access              | Definición de perfiles de pacientes, cuidadoras, invitaciones y control de familiares autorizados.                   |
| Gabriel Yanac   | Assets, Dashboard & Emergency         | Definición de evidencias clínicas, dashboard familiar, historial consolidado y resumen de emergencia.                |

El equipo trabajó con una separación por bounded contexts y revisiones cruzadas entre líderes y colaboradores. La integración final se validó localmente ejecutando el frontend junto con JSON Server y recorriendo los flujos documentados en las evidencias de ejecución.

La matriz de responsabilidades expresa coordinación funcional; la tabla siguiente registra evidencia de autoría en Git. Ambas vistas son complementarias y no deben confundirse.

| **Team Member** | **Responsabilidad principal**                              | **Evidencia verificable**                                                                                                                                                                                                                                |
| --------------- | ---------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Paul Espinoza   | Monitoring & Clinical Records; consolidación del informe   | [`9025611`](https://github.com/Mobvite/Vitalita-Report/commit/9025611), [`c1211c0`](https://github.com/Mobvite/Vitalita-Report/commit/c1211c0) y [`45c22d0`](https://github.com/Mobvite/Vitalita-Report/commit/45c22d0) actualizan evidencias de Trello. |
| Alicia Navarro  | IAM & Shared Experience; Landing Page                      | [`d3ac3ce`](https://github.com/Mobvite/langing-page/commit/d3ac3ceee8190766d906ad60676146873c49130f) incorpora contenido legal bilingüe en la versión desplegada.                                                                                        |
| Jack Roque      | Planning, Subscriptions & Integration; integración técnica | [`878de7e`](https://github.com/Mobvite/vitalita-frontend/commit/878de7e48c6477dea69d8760eee46b792e66a02d) integra monitoreo y [`3e149ab`](https://github.com/Mobvite/Vitalita-Report/commit/3e149ab) corrige trazabilidad arquitectónica.                |
| Jorge Videla    | Profiles & Family Access; evidencia de Sprint              | [`a2eb39f`](https://github.com/Mobvite/Vitalita-Report/commit/a2eb39f) documenta las evidencias del Sprint 2.                                                                                                                                            |
| Gabriel Yanac   | Assets, Dashboard & Emergency; diagramas                   | [`c82128e`](https://github.com/Mobvite/Vitalita-Report/commit/c82128e) y [`cf476bc`](https://github.com/Mobvite/Vitalita-Report/commit/cf476bc) corrigen diagramas generales.                                                                            |

### 5.2.3. Sprint 3

El Sprint 3 se enfocó en reemplazar progresivamente la API provisional por el backend real de Vitalita. El incremento se implementó con ASP.NET Core y .NET 10, aplicando DDD, bounded contexts, Entity Framework Core, MySQL, autenticación JWT, autorización por roles, localización de errores, pruebas automatizadas y documentación OpenAPI. La evidencia de desarrollo se consultó en `origin/develop` del repositorio [Mobvite/vitalita-backend](https://github.com/Mobvite/vitalita-backend/tree/develop).

#### 5.2.3.1. Sprint Planning 3

| Campo                          | Detalle                                                                                                                                                                                                  |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sprint                         | Sprint 3                                                                                                                                                                                                 |
| Fecha de inicio                | 06/11/2026                                                                                                                                                                                               |
| Fecha de cierre                | 12/11/2026                                                                                                                                                                                               |
| Hora                           | 08:00 PM                                                                                                                                                                                                 |
| Lugar                          | Reunión virtual vía Google Meet                                                                                                                                                                          |
| Prepared By                    | Equipo Vitalita                                                                                                                                                                                          |
| Participantes                  | Paul Espinoza, Alicia Navarro, Jack Roque, Jorge Videla y Gabriel Yanac                                                                                                                                  |
| Sprint 2 Review Summary        | Se dejó una primera versión funcional del frontend y una API provisional basada en JSON Server, con los flujos principales navegables.                                                                   |
| Sprint 2 Retrospective Summary | El equipo identificó la necesidad de sustituir progresivamente la API provisional, centralizar reglas de negocio en un backend persistente y mejorar la trazabilidad entre historias, commits y pruebas. |
| Sprint 3 Goal                  | Implementar los contextos IAM, Profiles, Family Access y Monitoring del backend real, con persistencia MySQL, autorización, pruebas automatizadas y documentación OpenAPI.                               |
| Sprint 3 Velocity              | **34 Story Points**                                                                                                                                                                                      |
| Sum of Story Points            | **34 Story Points**                                                                                                                                                                                      |
| Resultado esperado             | API REST local funcional, con migraciones, políticas de acceso, pruebas, scripts HTTP y Swagger disponible en `http://localhost:5240/swagger`.                                                           |

El objetivo se dividió en quince work items técnicos para mantener una granularidad suficiente de seguimiento. La integración con el frontend se mantuvo como actividad progresiva, porque la API provisional aún existe como compatibilidad durante la transición.

#### 5.2.3.2. Aspect Leaders and Collaborators

La organización del Sprint 3 se realizó por bounded contexts y capacidades transversales. La matriz siguiente representa responsabilidades de planificación; la autoría efectiva se verifica por separado mediante Git.

| Bounded context / aspecto    | Líder de planificación | Colaboradores                 | Resultado esperado                                                      |
| ---------------------------- | ---------------------- | ----------------------------- | ----------------------------------------------------------------------- |
| IAM y autenticación          | Alicia Navarro         | Jack Roque, Paul Espinoza     | Sign-up, sign-in, JWT, claims, usuario actual y refresh.                |
| Users                        | Jack Roque             | Alicia Navarro, Gabriel Yanac | Consulta pública por correo y operaciones protegidas de usuarios.       |
| Profiles                     | Jorge Videla           | Alicia Navarro, Gabriel Yanac | Perfiles de cuidador y familiar, adultos mayores y reglas de ownership. |
| Family Access                | Jorge Videla           | Paul Espinoza, Jack Roque     | Invitaciones, aceptación, revocación y acceso de lectura.               |
| Monitoring                   | Paul Espinoza          | Jorge Videla, Jack Roque      | Reportes diarios, signos vitales y medicamentos.                        |
| Persistencia y migraciones   | Jack Roque             | Gabriel Yanac, Jorge Videla   | Entity Framework Core, MySQL, repositorios y migraciones.               |
| Pruebas y calidad            | Gabriel Yanac          | Paul Espinoza, Alicia Navarro | Pruebas de dominio, servicios, políticas e integración.                 |
| Documentación y Swagger      | Jorge Videla           | Paul Espinoza, Jack Roque     | OpenAPI, ejemplos HTTP, scripts y localización.                         |
| Integración frontend/backend | Equipo Vitalita        | Todos los integrantes         | Sustitución gradual del API provisional mediante contratos compatibles. |

La asignación anterior expresa liderazgo colaborativo para el Sprint. No se presenta como una lista de autores de código: en el historial disponible, la implementación del backend y las integraciones de ramas corresponden a Jack Roque, que figura en Git como `UPC-Skylar` y `Jack Tello`.

| Integrante / autor Git                   | Evidencia verificable                                                                                                                  | Alcance observado                                                                                                                             |
| ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Jack Roque (`UPC-Skylar` / `Jack Tello`) | Commits de IAM, Profiles, Monitoring, pruebas y documentación en `origin/develop`; merges `850e175`, `4ab611e`, `88bd8fb` y `dcfe6f0`. | Implementación principal de dominios, servicios, persistencia, controladores y pruebas, e integración de ramas de IAM, Profiles y Monitoring. |
| Equipo Vitalita                          | Matriz de planificación, contratos y revisión del informe.                                                                             | Coordinación de responsabilidades y preparación de la integración frontend.                                                                   |

#### 5.2.3.3. Sprint Backlog 3

El backlog se reconstruyó a partir de los módulos, commits, scripts y pruebas presentes en el backend. Las estimaciones de horas y Story Points corresponden a la planificación del Sprint y se mantienen consistentes con la velocidad comprometida.

| Technical Story | ID        | Technical story / work item                                               | Evidencia                                   | Assigned To                | Estado     |        SP |    Horas |
| --------------- | --------- | ------------------------------------------------------------------------- | ------------------------------------------- | -------------------------- | ---------- | --------: | -------: |
| TS01            | ST03-01   | Configurar la fundación de la API, solución, entorno local y MySQL.       | `README.md`, `Vitalita.sln`                 | Jack Roque                 | Done       |         2 |        3 |
| TS01            | ST03-02   | Implementar sign-up, sign-in, hashing y emisión de JWT.                   | `5308019`, `29bde73`                        | Jack Roque                 | Done       |         3 |        5 |
| TS01            | ST03-03   | Implementar usuario actual, refresh y búsqueda de usuarios.               | `7ccddcd`, `29bde73`, `a36857e`             | Jack Roque                 | Done       |         2 |        3 |
| TS02            | ST03-04   | Implementar Profiles: cuidadores, familiares y adultos mayores.           | `0b1df83`, `5b54369`                        | Jack Roque                 | Done       |         3 |        5 |
| TS03            | ST03-05   | Implementar Family Access y la facade de Profiles.                        | `940321f`, `4ab611e`                        | Jack Roque                 | Done       |         2 |        3 |
| TS04            | ST03-06   | Crear agregados y reglas de dominio de Monitoring.                        | `36048a1`                                   | Jack Roque                 | Done       |         3 |        6 |
| TS04            | ST03-07   | Implementar servicios de aplicación y políticas de acceso.                | `c9bb446`                                   | Jack Roque                 | Done       |         3 |        5 |
| TS04            | ST03-08   | Configurar persistencia, repositorios y migración `AddMonitoring`.        | `58d92a0`, `bea0979`                        | Jack Roque                 | Done       |         3 |        7 |
| TS04            | ST03-09   | Exponer controladores REST y recursos de Monitoring.                      | `ab5405c`                                   | Jack Roque                 | Done       |         3 |        6 |
| TS04            | ST03-10   | Incorporar validaciones y errores localizados `application/problem+json`. | `81d52ce`, `ab5405c`                        | Jack Roque                 | Done       |         2 |        4 |
| TS01–TS04       | ST03-11   | Configurar OpenAPI, Swagger UI y esquema Bearer.                          | `5ab46f9`, `a36857e`                        | Jack Roque                 | Done       |         1 |        2 |
| TS01–TS04       | ST03-12   | Documentar ejemplos HTTP y scripts reproducibles.                         | `387a513`, `43e6c95`                        | Jack Roque                 | Done       |         1 |        2 |
| TS01–TS04       | ST03-13   | Implementar pruebas de dominio, servicios y políticas.                    | `c0c3c66`, `6654ca7`, `3f4df20`             | Jack Roque                 | Done       |         3 |        4 |
| TS01–TS04       | ST03-14   | Ejecutar pruebas de integración y validación smoke local.                 | `Vitalita.API.IntegrationTests`             | Jack Roque                 | Done       |         2 |        4 |
| TS01–TS04       | ST03-15   | Preparar la sustitución progresiva del API provisional en frontend.       | Contratos REST y configuración del frontend | Jack Roque, Alicia Navarro | In-Process |         1 |        3 |
|                 | **Total** |                                                                           |                                             |                            |            | **34 SP** | **62 h** |

No existe evidencia de un tablero real del Sprint 3 en este repositorio; por ello se conserva esta reconstrucción documental y no se incorpora una captura de tablero.

#### 5.2.3.4. Development Evidence for Sprint Review

La tabla contiene commits verificables en `Mobvite/vitalita-backend`, rama `develop`, consultados desde `origin/develop`.

| Repositorio      | Rama    | Commit                                                                | Mensaje                                                                | Autor      | Fecha      | Alcance                                              |
| ---------------- | ------- | --------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------- | ---------- | ---------------------------------------------------- |
| vitalita-backend | develop | [0b1df83](https://github.com/Mobvite/vitalita-backend/commit/0b1df83) | `feat(profiles): add domain model`                                     | UPC-Skylar | 11/11/2026 | Modelo de dominio de Profiles.                       |
| vitalita-backend | develop | [5b54369](https://github.com/Mobvite/vitalita-backend/commit/5b54369) | `feat(profiles): add rest controllers, resources and localization`     | UPC-Skylar | 11/11/2026 | Controladores y recursos de Profiles.                |
| vitalita-backend | develop | [387a513](https://github.com/Mobvite/vitalita-backend/commit/387a513) | `docs(profiles): add http samples, flow script and profiles rules`     | UPC-Skylar | 11/11/2026 | Ejemplos HTTP y flujo de Profiles.                   |
| vitalita-backend | develop | [6654ca7](https://github.com/Mobvite/vitalita-backend/commit/6654ca7) | `test(profiles): add domain, policy, service and facade tests`         | UPC-Skylar | 11/11/2026 | Pruebas del bounded context Profiles.                |
| vitalita-backend | develop | [29bde73](https://github.com/Mobvite/vitalita-backend/commit/29bde73) | `feat(iam): add me and refresh authentication endpoints`               | UPC-Skylar | 11/11/2026 | Endpoints de autenticación complementarios.          |
| vitalita-backend | develop | [ac96e5f](https://github.com/Mobvite/vitalita-backend/commit/ac96e5f) | `test(iam): add current user and token refresh tests`                  | UPC-Skylar | 11/11/2026 | Pruebas de `me` y refresh.                           |
| vitalita-backend | develop | [a36857e](https://github.com/Mobvite/vitalita-backend/commit/a36857e) | `docs(iam): document me and refresh endpoints`                         | UPC-Skylar | 11/11/2026 | Documentación de autenticación.                      |
| vitalita-backend | develop | [36048a1](https://github.com/Mobvite/vitalita-backend/commit/36048a1) | `feat(monitoring): add domain model`                                   | UPC-Skylar | 11/11/2026 | Agregados `DailyReport`, `VitalSign` y `Medication`. |
| vitalita-backend | develop | [c9bb446](https://github.com/Mobvite/vitalita-backend/commit/c9bb446) | `feat(monitoring): add application services and access policy`         | UPC-Skylar | 11/11/2026 | Servicios y autorización.                            |
| vitalita-backend | develop | [58d92a0](https://github.com/Mobvite/vitalita-backend/commit/58d92a0) | `feat(monitoring): add persistence configuration and repositories`     | UPC-Skylar | 11/11/2026 | Persistencia y repositorios.                         |
| vitalita-backend | develop | [ab5405c](https://github.com/Mobvite/vitalita-backend/commit/ab5405c) | `feat(monitoring): add rest controllers, resources and localization`   | UPC-Skylar | 11/11/2026 | Controladores y respuestas localizadas.              |
| vitalita-backend | develop | [bea0979](https://github.com/Mobvite/vitalita-backend/commit/bea0979) | `feat(monitoring): add AddMonitoring migration`                        | UPC-Skylar | 11/11/2026 | Migración de Monitoring.                             |
| vitalita-backend | develop | [3f4df20](https://github.com/Mobvite/vitalita-backend/commit/3f4df20) | `test(monitoring): add domain, policy and service tests`               | UPC-Skylar | 11/11/2026 | Pruebas de Monitoring.                               |
| vitalita-backend | develop | [43e6c95](https://github.com/Mobvite/vitalita-backend/commit/43e6c95) | `docs(monitoring): add http samples, flow script and monitoring rules` | UPC-Skylar | 11/11/2026 | Scripts y reglas de Monitoring.                      |
| vitalita-backend | develop | [dcfe6f0](https://github.com/Mobvite/vitalita-backend/commit/dcfe6f0) | Merge pull request `feature/monitoring`                                | Jack Tello | 11/11/2026 | Integración del incremento en `develop`.             |

#### 5.2.3.5. Execution Evidence for Sprint Review

Al término del Sprint 3, el backend local se validó con una instancia MySQL aislada y con el servidor ASP.NET Core ejecutándose en `http://localhost:5240`. La especificación OpenAPI publicada por la aplicación registra **20 rutas y 37 operaciones** organizadas en nueve tags.

**Arquitectura implementada:**

| Capa / bounded context | Responsabilidad                                                             | Evidencia                                                                       |
| ---------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Shared Kernel          | Configuración, claims, localización, `ProblemDetails` y utilidades comunes. | `Vitalita.Shared`, pruebas compartidas y respuestas `application/problem+json`. |
| IAM                    | Usuarios, roles, estados, sign-up, sign-in, usuario actual y refresh.       | Endpoints de Authentication y Users, JWT Bearer.                                |
| Profiles               | Cuidadores, familiares, adultos mayores y acceso familiar.                  | `IProfilesContextFacade`, reglas de ownership y migración de Profiles.          |
| Monitoring             | Reportes diarios, signos vitales y medicamentos.                            | Agregados, servicios, repositorios, controladores y migración `AddMonitoring`.  |
| API                    | Adaptadores HTTP, recursos, validaciones y documentación OpenAPI.           | `Vitalita.API`, Swagger UI y `Vitalita.API.http`.                               |

**Mapa de recursos documentados:**

| Bounded context | Recursos                                                       | Operaciones principales                                                                       |
| --------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Authentication  | `authentication`                                               | Sign-up, sign-in, `me` y refresh.                                                             |
| Users           | `users`                                                        | Consulta pública por correo, lista protegida, creación, actualización y desactivación lógica. |
| Profiles        | `caregiver-profiles`, `family-member-profiles`, `older-adults` | GET, GET por id, POST y PUT.                                                                  |
| Family Access   | `family-access`                                                | Consulta pública por código, invitación, aceptación, actualización y revocación.              |
| Monitoring      | `daily-reports`, `vital-signs`, `medications`                  | Listado, consulta individual, creación y actualización/desactivación.                         |

**Evidencia visual disponible:**

![Swagger UI - overview](assets/images/sprint-03/swagger-overview.png)

_Figura 53. Vista general de Vitalita API v1 en Swagger UI, con servidor local y autorización disponible._

![Swagger UI - family access and profiles](assets/images/sprint-03/swagger-family-access-profiles.png)

_Figura 54. Endpoints de Family Access y Family Member Profiles documentados en Swagger._

![Swagger UI - older adults and daily reports](assets/images/sprint-03/swagger-older-adults-daily-reports.png)

_Figura 55. Endpoints de Older Adults y Daily Reports para gestionar información del adulto mayor._

![Swagger UI - medications and vital signs](assets/images/sprint-03/swagger-medications-vital-signs.png)

_Figura 56. Endpoints de Medications y Vital Signs para registrar el monitoreo clínico._

![OpenAPI JSON local](assets/images/sprint-03/openapi-json-local.png)

_Evidencia visual adicional 1. Documento OpenAPI JSON disponible en el servidor local._

![Respuesta 200 de usuarios](assets/images/sprint-03/api-users-200.png)

_Evidencia visual adicional 2. Respuesta `200 OK` de la búsqueda pública de usuarios por correo._

![Respuesta 401 sin autenticación](assets/images/sprint-03/api-older-adults-401.png)

_Evidencia visual adicional 3. Respuesta `401 Unauthorized` al consultar adultos mayores sin bearer token._

**Pruebas y escenarios:**

- `dotnet test Vitalita.API.Tests --no-build --no-restore --verbosity minimal`: **259 pruebas aprobadas, 0 errores** en la ejecución local verificada.
- `GET /api/v1/users?email=admin@vitalita.local`: respuesta `200 OK` con búsqueda pública por correo.
- `GET /api/v1/older-adults` sin token: respuesta `401 Unauthorized` con `application/problem+json`.
- Swagger UI y OpenAPI JSON: disponibles localmente y con los recursos agrupados por tag.
- Los escenarios `400` por validación y `403` por ownership de Monitoring no forman parte de la evidencia ejecutada en este Sprint; en el Sprint 4 quedaron cubiertos por las pruebas de integración de la rama `develop` de `vitalita-backend`: [`MonitoringEndpointsTests.cs`](https://github.com/Mobvite/vitalita-backend/blob/develop/Vitalita.API.IntegrationTests/MonitoringEndpointsTests.cs) (commit `a8e5419`, 13/11/2026), con `VitalSign_OutOfRangeOrWithoutDiastolic_Returns400WithTheFieldMessage` y `FutureReportDate_AndInvalidMedicationData_Return400` para `400`, y `FamilyMember_CannotWriteRecords` y `AnotherCaregiver_IsForbidden_AndAnUnknownOlderAdultIs403Not404` para `403`; y [`MonitoringRecordsEndpointsTests.cs`](https://github.com/Mobvite/vitalita-backend/blob/develop/Vitalita.API.IntegrationTests/MonitoringRecordsEndpointsTests.cs) (commit `9ad0b35`, 02/12/2026), con `Dose_WithAMedicationOfAnotherOlderAdult_Returns400_AndAnInvalidTimeReturns400` e `InvalidEnumsAndMovingARecord_Return400And409` para `400`, y `FamilyMember_ReadsButCannotWrite_AndOthersAreForbidden` para `403`.

#### 5.2.3.6. Services Documentation Evidence for Sprint Review

La API utiliza rutas `api/v1/<kebab-case-plural>`, JSON en `camelCase`, enums como strings y respuestas de error compatibles con RFC 7807 mediante `application/problem+json`.

| Bounded context | Endpoint                              | Método(s)        | Descripción                                                     |
| --------------- | ------------------------------------- | ---------------- | --------------------------------------------------------------- |
| Authentication  | `/api/v1/authentication/sign-up`      | POST             | Registrar una cuenta Caregiver o FamilyMember.                  |
| Authentication  | `/api/v1/authentication/sign-in`      | POST             | Autenticar y devolver un JWT.                                   |
| Authentication  | `/api/v1/authentication/me`           | GET              | Obtener el usuario asociado al token.                           |
| Authentication  | `/api/v1/authentication/refresh`      | POST             | Renovar un token válido.                                        |
| Users           | `/api/v1/users`                       | GET, POST        | Buscar usuarios por correo o administrar usuarios autenticados. |
| Users           | `/api/v1/users/{id}`                  | GET, PUT, DELETE | Consultar, actualizar o desactivar lógicamente un usuario.      |
| Profiles        | `/api/v1/caregiver-profiles`          | GET, POST        | Listar o crear perfiles de cuidador.                            |
| Profiles        | `/api/v1/caregiver-profiles/{id}`     | GET, PUT         | Consultar o actualizar un perfil de cuidador.                   |
| Profiles        | `/api/v1/family-member-profiles`      | GET, POST        | Listar o crear perfiles de familiar.                            |
| Profiles        | `/api/v1/family-member-profiles/{id}` | GET, PUT         | Consultar o actualizar un perfil de familiar.                   |
| Profiles        | `/api/v1/older-adults`                | GET, POST        | Listar o registrar adultos mayores.                             |
| Profiles        | `/api/v1/older-adults/{id}`           | GET, PUT         | Consultar o actualizar un adulto mayor.                         |
| Family Access   | `/api/v1/family-access`               | GET, POST        | Buscar invitaciones o invitar a un familiar.                    |
| Family Access   | `/api/v1/family-access/{id}`          | GET, PUT         | Consultar, aceptar, actualizar o revocar un acceso.             |
| Monitoring      | `/api/v1/daily-reports`               | GET, POST        | Listar o registrar reportes diarios.                            |
| Monitoring      | `/api/v1/daily-reports/{id}`          | GET, PUT         | Consultar o actualizar un reporte.                              |
| Monitoring      | `/api/v1/vital-signs`                 | GET, POST        | Listar o registrar signos vitales.                              |
| Monitoring      | `/api/v1/vital-signs/{id}`            | GET, PUT         | Consultar o corregir un signo vital.                            |
| Monitoring      | `/api/v1/medications`                 | GET, POST        | Listar o registrar medicamentos.                                |
| Monitoring      | `/api/v1/medications/{id}`            | GET, PUT         | Consultar, actualizar o desactivar un medicamento.              |

| Elemento técnico     | Referencia                                                                                             |
| -------------------- | ------------------------------------------------------------------------------------------------------ |
| API pública          | [https://vitalita-api.onrender.com](https://vitalita-api.onrender.com)                                 |
| Health check público | [https://vitalita-api.onrender.com/health](https://vitalita-api.onrender.com/health)                   |
| Scalar público       | [https://vitalita-api.onrender.com/scalar](https://vitalita-api.onrender.com/scalar)                   |
| OpenAPI JSON público | [https://vitalita-api.onrender.com/openapi/v1.json](https://vitalita-api.onrender.com/openapi/v1.json) |
| API REST pública     | `https://vitalita-api.onrender.com/api/v1`                                                             |
| Swagger UI           | [http://localhost:5240/swagger](http://localhost:5240/swagger)                                         |
| OpenAPI JSON         | [http://localhost:5240/swagger/v1/swagger.json](http://localhost:5240/swagger/v1/swagger.json)         |
| API base local       | `http://localhost:5240/api/v1`                                                                         |
| Ejemplos HTTP        | `Vitalita.API/Vitalita.API.http`                                                                       |
| Flujo de Profiles    | `scripts/profiles-flow.sh`                                                                             |
| Flujo de Monitoring  | `scripts/monitoring-flow.sh`                                                                           |
| Autenticación        | `Authorization: Bearer <token>`                                                                        |
| Localización         | `Accept-Language: es` o `en`                                                                           |
| Errores              | `application/problem+json` con extensión `message`                                                     |

_Desde TB2 la documentación se sirve con Scalar; las capturas de Swagger UI se conservan como evidencia del Sprint 3._

El backend usa `IProfilesContextFacade` como ACL para que Monitoring consulte ownership y acceso familiar sin duplicar la lógica de Profiles. Los scripts y ejemplos HTTP permiten repetir los flujos contra `API_URL=http://localhost:5240`.

#### 5.2.3.7. Software Deployment Evidence for Sprint Review

| Producto                          | Plataforma         | URL                                                                                                              | Estado                                                   |
| --------------------------------- | ------------------ | ---------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Backend ASP.NET Core              | Render             | [vitalita-api.onrender.com](https://vitalita-api.onrender.com)                                                   | Publicado desde `origin/main`                            |
| Health check                      | Render             | [vitalita-api.onrender.com/health](https://vitalita-api.onrender.com/health)                                     | Verificado con HTTP `200`                                |
| Scalar                            | Render             | [vitalita-api.onrender.com/scalar](https://vitalita-api.onrender.com/scalar)                                     | Publicado                                                |
| OpenAPI JSON                      | Render             | [vitalita-api.onrender.com/openapi/v1.json](https://vitalita-api.onrender.com/openapi/v1.json)                   | Publicado                                                |
| Persistencia                      | TiDB Cloud Starter | Instancia `vitalita`, AWS Oregon (`us-west-2`)                                                                   | Activa y compatible con MySQL                            |
| Backend ASP.NET Core (desarrollo) | Entorno local      | `http://localhost:5240`                                                                                          | Verificado localmente                                    |
| Frontend Web Application          | Render             | [vitalita-frontend.onrender.com/iam/sign-in](https://vitalita-frontend.onrender.com/iam/sign-in)                 | Publicado                                                |
| API provisional del frontend      | Render             | [vitalita-fake-api.onrender.com/api/v1/older-adults](https://vitalita-fake-api.onrender.com/api/v1/older-adults) | Publicada; se conserva durante la integración progresiva |
| Landing Page                      | GitHub Pages       | [mobvite.github.io/langing-page](https://mobvite.github.io/langing-page/)                                        | Publicado                                                |

_Desde TB2 la documentación se sirve con Scalar; las capturas de Swagger UI se conservan como evidencia del Sprint 3._

El despliegue público se generó desde `origin/main` después de integrar `develop` mediante el commit [`07259bcc62e890e780c9c3537fed613f2b158a4e`](https://github.com/Mobvite/vitalita-backend/commit/07259bcc62e890e780c9c3537fed613f2b158a4e). Render completó correctamente el primer despliegue y publicó el servicio en `https://vitalita-api.onrender.com`. La aplicación utiliza TiDB Cloud como persistencia administrada compatible con MySQL.

El entorno local se mantiene como alternativa reproducible para desarrollo: iniciar MySQL mediante Docker, configurar la cadena de conexión con user-secrets o variables de entorno, ejecutar las migraciones, iniciar `Vitalita.API` y comprobar Swagger, OpenAPI y los endpoints HTTP.

![Render backend deployment](assets/images/sprint-03/render-backend-deployment.png)

_Figura 57. Despliegue exitoso del backend Vitalita en Render desde la rama `main`, con la URL pública del servicio._

![Public Swagger on Render](assets/images/sprint-03/swagger-public-render.png)

_Figura 58. Swagger UI de Vitalita API v1 disponible públicamente en Render._

![TiDB Cloud production overview](assets/images/sprint-03/tidb-cloud-production-overview.png)

_Figura 59. Instancia `vitalita` activa en TiDB Cloud Starter, compatible con MySQL y desplegada en AWS Oregon (`us-west-2`)._

#### 5.2.3.8. Team Collaboration Insights during Sprint

El Sprint 3 combinó liderazgo planificado por bounded context con integración técnica mediante ramas y merges del repositorio backend.

| Actividad             | Evidencia                                                                                    | Insight de colaboración                                                                              |
| --------------------- | -------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Development           | Commits de IAM, Profiles y Monitoring en `origin/develop`.                                   | Se trabajó por incrementos funcionales y bounded contexts antes de integrar el backend.              |
| Testing               | Pruebas de dominio, servicios, políticas, IAM, Profiles y Monitoring.                        | La validación se incorporó junto con la implementación y no como una actividad aislada.              |
| Documentation         | README del backend, `Vitalita.API.http`, `profiles-flow.sh`, `monitoring-flow.sh` y OpenAPI. | Los contratos y flujos reproducibles facilitan la revisión cruzada y la futura integración frontend. |
| Integration           | Merges `850e175`, `4ab611e`, `88bd8fb` y `dcfe6f0`.                                          | Las ramas de IAM, Profiles y Monitoring se consolidaron en `develop`.                                |
| Frontend coordination | Contratos REST y API provisional todavía disponibles.                                        | La migración se plantea de forma gradual para evitar romper los flujos actuales del frontend.        |

Evidencia de contribuidores:

![InterviewValidation1](assets/images/others/contributors3.png)

### 5.2.4. Sprint 4

El Sprint 4 cierra la versión final de Vitalita para TB2. Integra la Web Application con Vitalita API en reemplazo de la API provisional, implementa los bounded contexts pendientes (Subscriptions con cobro real mediante Culqi, Monitoring restante, Planning y Asset Management), atiende las observaciones de AV2 (documentación con Scalar y GitFlow) y despliega la versión final de los tres productos.

#### 5.2.4.1. Sprint Planning 4

| Campo                          | Detalle                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sprint                         | Sprint 4                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Fecha de inicio                | 26/11/2026                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Fecha de cierre                | 30/11/2026                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Lugar                          | Reuniones virtuales por WhatsApp y Google Meet                                                                                                                                                                                                                                                                                                                                                                                    |
| Prepared By                    | Navarro Chang, Alicia Avril                                                                                                                                                                                                                                                                                                                                                                                                       |
| Participantes                  | Alicia Navarro y Jack Roque (desarrollo); Paul Espinoza, Jorge Videla y Gabriel Yanac (revisión y exposición)                                                                                                                                                                                                                                                                                                                     |
| Sprint 3 Review Summary        | Se implementaron en el backend real los contextos IAM, Profiles, Family Access y Monitoring (reportes diarios, signos vitales y medicamentos), con persistencia, JWT, pruebas y documentación OpenAPI, y se desplegó la API en Render con TiDB Cloud. La Web Application seguía consumiendo la API provisional.                                                                                                                   |
| Sprint 3 Retrospective Summary | El equipo identificó que faltaba integrar la Web Application con la API real, completar los contextos pendientes y aplicar GitFlow también en el repositorio del informe, en línea con la retroalimentación de AV2.                                                                                                                                                                                                               |
| Sprint 4 Goal                  | Our focus is on delivering the final, integrated version of Vitalita. We believe it gives caregivers and family members a single, reliable record of daily care backed by a persistent API, with paid plans charged through a real payment gateway. This will be confirmed when a caregiver can register, manage an older adult's care, invite a family member and upgrade to a paid plan with Culqi on the deployed application. |
| Sprint 4 Velocity              | **23 Story Points**                                                                                                                                                                                                                                                                                                                                                                                                               |
| Sum of Story Points            | **23 Story Points**                                                                                                                                                                                                                                                                                                                                                                                                               |

_En el Sprint 4 se comprometen las Technical Stories TS05, TS06, TS08, TS09 y TS10 (23 Story Points). Las User Stories ya se contabilizaron en el Sprint 2, contra la API provisional, y aquí solo se citan por trazabilidad._

#### 5.2.4.2. Aspect Leaders and Collaborators

La organización del Sprint 4 se realizó por bounded contexts y capacidades transversales. La matriz siguiente representa responsabilidades de planificación; la autoría efectiva se verifica por separado mediante Git.

| Bounded context / aspecto                                | Líder          | Colaboradores         | Resultado esperado                                                                  |
| -------------------------------------------------------- | -------------- | --------------------- | ----------------------------------------------------------------------------------- |
| Integración frontend/backend (IAM, Profiles, Monitoring) | Alicia Navarro | Jack Roque            | Web Application conectada a Vitalita API con JWT y renovación de sesión.            |
| Subscriptions y pagos (Culqi)                            | Alicia Navarro | Jack Roque            | Planes, suscripciones y cobro real con Culqi.                                       |
| Documentación de la API (Scalar)                         | Alicia Navarro | Jack Roque            | OpenAPI nativo y Scalar en reemplazo de Swagger UI.                                 |
| Monitoring restante                                      | Jack Roque     | Alicia Navarro        | Dosis, citas médicas, exámenes y actividades de cuidado.                            |
| Planning                                                 | Jack Roque     | Alicia Navarro        | Recordatorios y notificaciones.                                                     |
| Asset Management                                         | Jack Roque     | Alicia Navarro        | Evidencias de exámenes, activos clínicos y reporte de emergencia.                   |
| Despliegue final                                         | Jack Roque     | Alicia Navarro        | Backend y frontend finales en Render, variables de entorno y datos de demostración. |
| Informe y exposición                                     | Alicia Navarro | Todos los integrantes | Informe, keynote y video de exposición de TB2.                                      |

#### 5.2.4.3. Sprint Backlog 4

El Sprint Backlog 4 descompone las Technical Stories TS05, TS06, TS08, TS09 y TS10 y las User Stories que integran la Web Application en work items con estimación en horas, responsable y estado, siguiendo los estados To-do, In-Process, To-Review y Done del tablero del equipo.

**Trello Board:** [https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026](https://trello.com/invite/b/6af7782cc1fd65606098d031/ATTId2f30c5ae3fca690ebf5786331a9ae9a253D9E81/vitalita-product-backlog-y-sprints-2026)

| User Story / TS        | Work-Item ID | Title                                    | Description                                                                                                   | Estimation (Hours) | Assigned To                | Status |
| ---------------------- | ------------ | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------- | -----------------: | -------------------------- | ------ |
| US05, US06             | WI04-01      | Conexión base con la API                 | Cliente HTTP con token Bearer, idioma, renovación de sesión y errores ProblemDetails; sign-in contra la API.  |                  4 | Alicia Navarro             | Done   |
| US05, US31             | WI04-02      | Registro de cuidadora y familiar         | Registro de cuidadora y de familiar por código de invitación contra la API.                                   |                  3 | Alicia Navarro             | Done   |
| US07, US08, US09, US35 | WI04-03      | Perfiles y adultos mayores               | Carga y edición de perfiles; registro, edición y archivo de adultos mayores.                                  |                  4 | Alicia Navarro             | Done   |
| US11, US32             | WI04-04      | Acceso familiar                          | Invitaciones generadas por la API, listado y revocación de accesos.                                           |                  3 | Alicia Navarro             | Done   |
| US13, US14             | WI04-05      | Monitoreo en la Web Application          | Reportes diarios, signos vitales (presión sistólica/diastólica) y medicamentos contra la API.                 |                  4 | Alicia Navarro             | Done   |
| TS09                   | WI04-06      | Bounded context Subscriptions            | Dominio, persistencia, migración y endpoints de planes y suscripciones con los cinco planes precargados.      |                  6 | Alicia Navarro             | Done   |
| TS10                   | WI04-07      | Cobro con Culqi                          | Adaptador de Culqi (anticorrupción), pasarela simulada y endpoint de pagos con monto calculado desde el plan. |                  5 | Alicia Navarro             | Done   |
| US28, US29             | WI04-08      | Pantallas de planes y pago               | Catálogo de planes, checkout con Culqi e historial de pagos contra la API.                                    |                  4 | Alicia Navarro             | Done   |
| —                      | WI04-09      | Documentación con Scalar                 | Reemplazo de Swagger UI por OpenAPI nativo y Scalar; limpieza de configuraciones heredadas.                   |                  2 | Alicia Navarro             | Done   |
| TS05, US15             | WI04-10      | Administración de medicamentos           | Endpoints y pantalla de registro de dosis.                                                                    |                  4 | Jack Roque                 | Done   |
| TS05, US16, US17, US18 | WI04-11      | Citas y exámenes                         | Endpoints y pantallas de citas médicas, resultados y exámenes.                                                |                  6 | Jack Roque                 | Done   |
| TS05, US20             | WI04-12      | Actividades de cuidado                   | Endpoints y pantalla de terapias y actividades.                                                               |                  3 | Jack Roque                 | Done   |
| TS06, US19, US26       | WI04-13      | Asset Management                         | Evidencias de exámenes, activos clínicos y reporte de emergencia.                                             |                  6 | Jack Roque                 | Done   |
| TS08, US24, US25, US34 | WI04-14      | Planning                                 | Recordatorios y notificaciones.                                                                               |                  5 | Jack Roque                 | Done   |
| —                      | WI04-15      | Despliegue final y datos de demostración | Integración develop→main, despliegue en Render, variables de entorno y datos demo.                            |                  3 | Jack Roque, Alicia Navarro | Done   |
| **Total**              |              |                                          |                                                                                                               |             **62** |                            |        |

![Sprint 4 Trello board](assets/images/sprint-04/trello-board-sprint-4.png)

_Figura 60. Tablero de Trello del Sprint 4 de Vitalita con las listas To Do, In progress y Done del Sprint Backlog 4._

#### 5.2.4.4. Development Evidence for Sprint Review

La tabla contiene los commits del Sprint 4 (desde el 26/11/2026) de los repositorios `Mobvite/vitalita-frontend` y `Mobvite/vitalita-backend`, obtenidos con `git log` sobre los repositorios publicados en GitHub. La rama indicada es la rama de trabajo integrada en `develop` mediante pull request; las filas con rama `main` corresponden a los merges de `develop` hacia `main` que publican cada versión.

| Repositorio       | Rama                                 | Commit                                                                 | Mensaje                                                                                                     | Fecha      |
| ----------------- | ------------------------------------ | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ---------- |
| vitalita-frontend | `feature/backend-api-integration`    | [831247d](https://github.com/Mobvite/vitalita-frontend/commit/831247d) | `chore(config): point development environment to the vitalita api`                                          | 26/11/2026 |
| vitalita-frontend | `feature/backend-api-integration`    | [4aeffcb](https://github.com/Mobvite/vitalita-frontend/commit/4aeffcb) | `feat(shared): send bearer token and locale on api requests`                                                | 26/11/2026 |
| vitalita-frontend | `feature/backend-api-integration`    | [e055bb6](https://github.com/Mobvite/vitalita-frontend/commit/e055bb6) | `feat(iam): refresh expired tokens and handle problem details errors`                                       | 26/11/2026 |
| vitalita-frontend | `feature/backend-api-integration`    | [8502cf8](https://github.com/Mobvite/vitalita-frontend/commit/8502cf8) | `feat(iam): sign in against the vitalita api`                                                               | 26/11/2026 |
| vitalita-frontend | `feature/backend-api-integration`    | [a71e0a7](https://github.com/Mobvite/vitalita-frontend/commit/a71e0a7) | `test(iam): cover api interceptor and sign-in assembler`                                                    | 26/11/2026 |
| vitalita-frontend | `feature/iam-sign-up-api`            | [05f8009](https://github.com/Mobvite/vitalita-frontend/commit/05f8009) | `feat(iam): sign up caregivers against the vitalita api`                                                    | 26/11/2026 |
| vitalita-frontend | `feature/iam-sign-up-api`            | [feeea3c](https://github.com/Mobvite/vitalita-frontend/commit/feeea3c) | `feat(iam): sign up family members by invitation code`                                                      | 26/11/2026 |
| vitalita-frontend | `feature/iam-sign-up-api`            | [bc19137](https://github.com/Mobvite/vitalita-frontend/commit/bc19137) | `test(iam): cover caregiver and family sign-up flows`                                                       | 26/11/2026 |
| vitalita-frontend | `feature/profiles-monitoring-api`    | [c19ed01](https://github.com/Mobvite/vitalita-frontend/commit/c19ed01) | `fix(profiles): skip loading profiles without a session`                                                    | 26/11/2026 |
| vitalita-frontend | `feature/profiles-monitoring-api`    | [b18d0a7](https://github.com/Mobvite/vitalita-frontend/commit/b18d0a7) | `feat(profiles): load and update profiles from the vitalita api`                                            | 26/11/2026 |
| vitalita-frontend | `feature/profiles-monitoring-api`    | [4de3fdd](https://github.com/Mobvite/vitalita-frontend/commit/4de3fdd) | `feat(profiles): manage older adults through the vitalita api`                                              | 26/11/2026 |
| vitalita-frontend | `feature/profiles-monitoring-api`    | [16d73a0](https://github.com/Mobvite/vitalita-frontend/commit/16d73a0) | `feat(profiles): manage family access through the vitalita api`                                             | 26/11/2026 |
| vitalita-frontend | `feature/profiles-monitoring-api`    | [678318f](https://github.com/Mobvite/vitalita-frontend/commit/678318f) | `feat(monitoring): connect daily reports, vital signs and medications to the api`                           | 26/11/2026 |
| vitalita-frontend | `feature/profiles-monitoring-api`    | [0859332](https://github.com/Mobvite/vitalita-frontend/commit/0859332) | `test(monitoring): cover profiles and monitoring assemblers`                                                | 26/11/2026 |
| vitalita-frontend | `feature/profiles-monitoring-api`    | [c0ec16d](https://github.com/Mobvite/vitalita-frontend/commit/c0ec16d) | `fix(profiles): share concurrent profile loads`                                                             | 27/11/2026 |
| vitalita-frontend | `feature/subscriptions-api`          | [946c3e5](https://github.com/Mobvite/vitalita-frontend/commit/946c3e5) | `feat(shared): keep the problem details body on api errors`                                                 | 28/11/2026 |
| vitalita-frontend | `feature/subscriptions-api`          | [be4dfc7](https://github.com/Mobvite/vitalita-frontend/commit/be4dfc7) | `feat(subscriptions): subscribe and pay through the vitalita api`                                           | 28/11/2026 |
| vitalita-frontend | `feature/subscriptions-api`          | [43fbfe4](https://github.com/Mobvite/vitalita-frontend/commit/43fbfe4) | `test(subscriptions): cover assemblers and approved, rejected and retried payments`                         | 28/11/2026 |
| vitalita-frontend | `chore/production-api-url`           | [918bd2d](https://github.com/Mobvite/vitalita-frontend/commit/918bd2d) | `chore(config): point the production build to the vitalita api`                                             | 28/11/2026 |
| vitalita-frontend | `chore/production-api-url`           | [bf4b540](https://github.com/Mobvite/vitalita-frontend/commit/bf4b540) | `feat(config): hide the features the api does not support behind flags`                                     | 28/11/2026 |
| vitalita-frontend | `chore/production-api-url`           | [00e2749](https://github.com/Mobvite/vitalita-frontend/commit/00e2749) | `test(config): cover the feature flags`                                                                     | 28/11/2026 |
| vitalita-frontend | `chore/production-api-url`           | [ac98b52](https://github.com/Mobvite/vitalita-frontend/commit/ac98b52) | `docs(readme): describe the production api and the feature flags`                                           | 28/11/2026 |
| vitalita-frontend | `chore/production-api-url`           | [fd9808a](https://github.com/Mobvite/vitalita-frontend/commit/fd9808a) | `feat(config): leave recent exams out of the emergency summary without the api`                             | 28/11/2026 |
| vitalita-frontend | `chore/production-api-url`           | [a803510](https://github.com/Mobvite/vitalita-frontend/commit/a803510) | `fix(profiles): show family members only their own access`                                                  | 28/11/2026 |
| vitalita-frontend | `chore/production-api-url`           | [a0304bb](https://github.com/Mobvite/vitalita-frontend/commit/a0304bb) | `fix(asset-management): do not request the caregiver plan as a family member`                               | 28/11/2026 |
| vitalita-frontend | `main`                               | [2ff91e6](https://github.com/Mobvite/vitalita-frontend/commit/2ff91e6) | Merge pull request #42 (`develop` → `main`)                                                                 | 28/11/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [34b2882](https://github.com/Mobvite/vitalita-frontend/commit/34b2882) | `feat(config): turn on the monitoring, planning and asset management flags`                                 | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [22e346c](https://github.com/Mobvite/vitalita-frontend/commit/22e346c) | `fix(shared): translate 409 and per-resource errors for monitoring and planning`                            | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [7648b6e](https://github.com/Mobvite/vitalita-frontend/commit/7648b6e) | `fix(asset-management): translate evidence errors and reuse the uploaded asset on retry`                    | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [b0a00d9](https://github.com/Mobvite/vitalita-frontend/commit/b0a00d9) | `fix(shared): prevent double submits and show validation errors per field`                                  | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [68931fc](https://github.com/Mobvite/vitalita-frontend/commit/68931fc) | `feat(monitoring): add smart forms for medications, appointments, exams, reminders and notes`               | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [0cac48f](https://github.com/Mobvite/vitalita-frontend/commit/0cac48f) | `feat(subscriptions): compare plans in my subscription and link plan limits to them`                        | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [3166fc1](https://github.com/Mobvite/vitalita-frontend/commit/3166fc1) | `feat(profiles): suggest health data and show contact and detail of each older adult`                       | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [04b8181](https://github.com/Mobvite/vitalita-frontend/commit/04b8181) | `style(shared): improve responsive layout and visual polish for mobile screens`                             | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [4745cad](https://github.com/Mobvite/vitalita-frontend/commit/4745cad) | `feat(profiles): add profile photo and suggestions to my profile`                                           | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [d726d2a](https://github.com/Mobvite/vitalita-frontend/commit/d726d2a) | `style(profiles): make the avatar the photo picker`                                                         | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [f7ff331](https://github.com/Mobvite/vitalita-frontend/commit/f7ff331) | `feat(shared): use the official vitalita logo`                                                              | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [6b57c6f](https://github.com/Mobvite/vitalita-frontend/commit/6b57c6f) | `style(shared): redesign the language switcher`                                                             | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [8f95ce2](https://github.com/Mobvite/vitalita-frontend/commit/8f95ce2) | `fix(iam): clarify how family members sign up`                                                              | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [344e333](https://github.com/Mobvite/vitalita-frontend/commit/344e333) | `style(shared): polish mobile header and navigation drawer`                                                 | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [65d2afd](https://github.com/Mobvite/vitalita-frontend/commit/65d2afd) | `feat(monitoring): group blood pressure and show live ranges in vital signs`                                | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [f1971c3](https://github.com/Mobvite/vitalita-frontend/commit/f1971c3) | `style(shared): add the vitalita theme preset and brand colors`                                             | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [bd951fe](https://github.com/Mobvite/vitalita-frontend/commit/bd951fe) | `fix(shared): remove duplicated page titles and unify section names`                                        | 02/12/2026 |
| vitalita-frontend | `feature/enable-remaining-contexts`  | [52f834a](https://github.com/Mobvite/vitalita-frontend/commit/52f834a) | `feat(profiles): add an optional photo to older adults`                                                     | 02/12/2026 |
| vitalita-frontend | `main`                               | [258fb38](https://github.com/Mobvite/vitalita-frontend/commit/258fb38) | Merge pull request #44 (`develop` → `main`)                                                                 | 02/12/2026 |
| vitalita-frontend | `feature/family-member-profile`      | [f286d96](https://github.com/Mobvite/vitalita-frontend/commit/f286d96) | `feat(profiles): let family members edit their profile and photo`                                           | 02/12/2026 |
| vitalita-frontend | `main`                               | [04d4c7d](https://github.com/Mobvite/vitalita-frontend/commit/04d4c7d) | Merge pull request #46 (`develop` → `main`)                                                                 | 02/12/2026 |
| vitalita-backend  | `feature/subscriptions`              | [6d62a15](https://github.com/Mobvite/vitalita-backend/commit/6d62a15)  | `feat(subscriptions): add domain model`                                                                     | 27/11/2026 |
| vitalita-backend  | `feature/subscriptions`              | [9ab0fbe](https://github.com/Mobvite/vitalita-backend/commit/9ab0fbe)  | `feat(subscriptions): add application services and payment gateway port`                                    | 27/11/2026 |
| vitalita-backend  | `feature/subscriptions`              | [404bf5c](https://github.com/Mobvite/vitalita-backend/commit/404bf5c)  | `feat(subscriptions): add persistence and seed the plan catalog`                                            | 27/11/2026 |
| vitalita-backend  | `feature/subscriptions`              | [33a9edc](https://github.com/Mobvite/vitalita-backend/commit/33a9edc)  | `feat(subscriptions): add culqi payment gateway and simulated fallback`                                     | 27/11/2026 |
| vitalita-backend  | `feature/subscriptions`              | [dae5528](https://github.com/Mobvite/vitalita-backend/commit/dae5528)  | `feat(subscriptions): add plans, subscriptions and payments endpoints`                                      | 27/11/2026 |
| vitalita-backend  | `feature/subscriptions`              | [73a9202](https://github.com/Mobvite/vitalita-backend/commit/73a9202)  | `test(subscriptions): add domain, command service and gateway unit tests`                                   | 27/11/2026 |
| vitalita-backend  | `feature/subscriptions`              | [823cfa5](https://github.com/Mobvite/vitalita-backend/commit/823cfa5)  | `docs(subscriptions): document endpoints and culqi secret key`                                              | 27/11/2026 |
| vitalita-backend  | `feature/scalar-api-docs`            | [53e273e](https://github.com/Mobvite/vitalita-backend/commit/53e273e)  | `refactor(shared): replace swagger ui with scalar api reference`                                            | 28/11/2026 |
| vitalita-backend  | `feature/scalar-api-docs`            | [822cd1c](https://github.com/Mobvite/vitalita-backend/commit/822cd1c)  | `test(shared): cover openapi document, security and scalar`                                                 | 28/11/2026 |
| vitalita-backend  | `feature/scalar-api-docs`            | [7e2874b](https://github.com/Mobvite/vitalita-backend/commit/7e2874b)  | `docs(shared): point api documentation links to scalar`                                                     | 28/11/2026 |
| vitalita-backend  | `feature/scalar-api-docs`            | [7cc3d22](https://github.com/Mobvite/vitalita-backend/commit/7cc3d22)  | `fix(shared): stop documenting request bodies with the cancellation token comment`                          | 28/11/2026 |
| vitalita-backend  | `feature/scalar-api-docs`            | [9c4a23a](https://github.com/Mobvite/vitalita-backend/commit/9c4a23a)  | `chore(shared): remove unused docker ignore entries and duplicated logging settings`                        | 28/11/2026 |
| vitalita-backend  | `feature/scalar-api-docs`            | [7b31608](https://github.com/Mobvite/vitalita-backend/commit/7b31608)  | `docs(shared): clean up the http request file and add subscriptions`                                        | 28/11/2026 |
| vitalita-backend  | `fix/subscriptions-plan-not-found`   | [5c2350a](https://github.com/Mobvite/vitalita-backend/commit/5c2350a)  | `fix(subscriptions): return 404 when the plan of a new subscription does not exist`                         | 28/11/2026 |
| vitalita-backend  | `main`                               | [2c4d20d](https://github.com/Mobvite/vitalita-backend/commit/2c4d20d)  | Merge pull request #16 (`develop` → `main`)                                                                 | 28/11/2026 |
| vitalita-backend  | `feature/remaining-bounded-contexts` | [9ad0b35](https://github.com/Mobvite/vitalita-backend/commit/9ad0b35)  | `feat(monitoring): add medication administrations, medical appointments, medical exams and care activities` | 02/12/2026 |
| vitalita-backend  | `feature/remaining-bounded-contexts` | [ba9bfb5](https://github.com/Mobvite/vitalita-backend/commit/ba9bfb5)  | `feat(planning): add reminders and notifications`                                                           | 02/12/2026 |
| vitalita-backend  | `feature/remaining-bounded-contexts` | [5a521ea](https://github.com/Mobvite/vitalita-backend/commit/5a521ea)  | `feat(asset-management): add clinical assets, exam evidences and emergency reports`                         | 02/12/2026 |
| vitalita-backend  | `main`                               | [dcc005d](https://github.com/Mobvite/vitalita-backend/commit/dcc005d)  | Merge pull request #19 (`develop` → `main`)                                                                 | 02/12/2026 |
| vitalita-backend  | `fix/scalar-tag-names`               | [bc9e7bc](https://github.com/Mobvite/vitalita-backend/commit/bc9e7bc)  | `docs(shared): use title case for the new openapi tags`                                                     | 02/12/2026 |
| vitalita-backend  | `main`                               | [3f3e1a0](https://github.com/Mobvite/vitalita-backend/commit/3f3e1a0)  | Merge pull request #21 (`develop` → `main`)                                                                 | 02/12/2026 |
| vitalita-backend  | `feature/older-adult-photo`          | [6ecdadb](https://github.com/Mobvite/vitalita-backend/commit/6ecdadb)  | `feat(profiles): add an optional photo to older adults`                                                     | 02/12/2026 |
| vitalita-backend  | `main`                               | [f7ac7a9](https://github.com/Mobvite/vitalita-backend/commit/f7ac7a9)  | Merge pull request #23 (`develop` → `main`)                                                                 | 02/12/2026 |
| vitalita-backend  | `feature/family-member-photo`        | [cf4da34](https://github.com/Mobvite/vitalita-backend/commit/cf4da34)  | `feat(profiles): add an optional photo to family member profiles`                                           | 02/12/2026 |
| vitalita-backend  | `main`                               | [39e50d3](https://github.com/Mobvite/vitalita-backend/commit/39e50d3)  | Merge pull request #25 (`develop` → `main`)                                                                 | 02/12/2026 |

#### 5.2.4.5. Execution Evidence for Sprint Review

**Video de evidencia de ejecución del Sprint 4**

El siguiente video presenta el recorrido de navegación desde
el Landing Page de Vitalita hasta la Web Application,
demostrando el proceso de autenticación, el acceso a la
Single Page Application.

- **Video:** [Ver evidencia de ejecución del Sprint 4](https://youtu.be/DzFHXwhCyXw?si=QgBkdeZ4tYu-zThH)
- **Duración:** 01:05

Al cierre del Sprint 4, la Web Application desplegada en Render consume Vitalita API en reemplazo de la API provisional. Las capturas se tomaron sobre la versión publicada con una cuenta de cuidadora y una de familiar de demostración, y se agrupan según el recorrido de cada usuario: cuidadora, familiar, suscripción y pago, y versión móvil.

##### Recorrido de la cuidadora

![Caregiver sign-in](assets/images/sprint-04/caregiver-sign-in.png)

_Figura 61. Inicio de sesión con selección de perfil (cuidadora o familiar), autenticado contra Vitalita API con JWT._

![Caregiver dashboard](assets/images/sprint-04/caregiver-dashboard.png)

_Figura 62. Panel de la cuidadora con el estado del adulto mayor seleccionado, últimos signos vitales, medicación del día y recordatorios._

![Older adults](assets/images/sprint-04/caregiver-older-adults.png)

_Figura 63. Listado de adultos mayores con el límite del plan, contacto de emergencia y acciones de edición y archivo._

![Older adult detail](assets/images/sprint-04/caregiver-older-adult-detail.png)

_Figura 64. Detalle del adulto mayor con foto, datos de salud, contacto de emergencia y accesos a medicación, exámenes y familiares._

![Register vital signs](assets/images/sprint-04/caregiver-health-summary-vital-signs.png)

_Figura 65. Registro de signos vitales con presión sistólica y diastólica agrupadas y rangos normales de referencia._

![Daily report](assets/images/sprint-04/caregiver-daily-report.png)

_Figura 66. Registro del reporte diario con estado de ánimo, condición general y observaciones de cuidado._

![Daily notes and care activities](assets/images/sprint-04/caregiver-care-activities.png)

_Figura 67. Notas diarias por categoría (observación, medicación, alimentación, síntomas y terapia) con el resumen del día._

![Manage medications](assets/images/sprint-04/caregiver-medications.png)

_Figura 68. Gestión de medicamentos activos con sus horarios de administración._

![Dose registration](assets/images/sprint-04/caregiver-dose-registration.png)

_Figura 69. Medicación del día con la dosis de las 08:00 marcada como administrada y la acción para registrar la de las 20:00._

![Medical appointments](assets/images/sprint-04/caregiver-medical-appointments.png)

_Figura 70. Citas médicas programadas con especialidad, profesional, lugar, fecha y estado._

![Medical exams](assets/images/sprint-04/caregiver-medical-exams.png)

_Figura 71. Exámenes médicos con indicadores, búsqueda, resultado registrado y evidencia adjunta._

![Exam evidences](assets/images/sprint-04/caregiver-exam-evidences.png)

_Figura 72. Evidencias de un examen con el archivo cargado y la zona para adjuntar nuevos documentos._

![Calendar and reminders](assets/images/sprint-04/caregiver-reminders.png)

_Figura 73. Calendario mensual con próximos eventos y recordatorios de medicación y citas._

![Emergency summary](assets/images/sprint-04/caregiver-emergency-summary.png)

_Figura 74. Resumen de emergencia con alergias, condiciones crónicas, medicación actual, últimos signos vitales y exámenes recientes, exportable a PDF._

![Invite family member](assets/images/sprint-04/caregiver-invite-family-member.png)

_Figura 75. Invitación de un familiar con acceso de solo lectura, indicando su correo y parentesco._

##### Recorrido del familiar

![Family dashboard](assets/images/sprint-04/family-dashboard.png)

_Figura 76. Panel del familiar con el estado del día, signos vitales, resumen de dosis y citas y últimos registros._

![Family notifications](assets/images/sprint-04/family-notifications.png)

_Figura 77. Notificaciones del familiar con el aviso de un nuevo resultado de examen._

![Older adult history](assets/images/sprint-04/family-older-adult-history.png)

_Figura 78. Historial consolidado del adulto mayor con filtros por palabra clave, fecha y tipo de registro._

##### Suscripción y pago

![Plan catalog](assets/images/sprint-04/caregiver-plan-catalog.png)

_Figura 79. Catálogo de planes Freemium, Pro y Agencia con el plan vigente destacado._

![Culqi checkout](assets/images/sprint-04/caregiver-culqi-checkout.png)

_Figura 80. Checkout de Culqi en modo prueba para el plan Agencia, con pago por tarjeta o Yape._

![My subscription](assets/images/sprint-04/caregiver-my-subscription.png)

_Figura 81. Suscripción activa con vigencia, uso del plan e historial de pagos aprobados y rechazados._

##### Versión móvil

![Mobile sign-in](assets/images/sprint-04/mobile-sign-in.png)

_Figura 82. Inicio de sesión en la versión móvil, con el selector de idioma en la cabecera._

#### 5.2.4.6. Services Documentation Evidence for Sprint Review

**Repositorio:** [https://github.com/Mobvite/vitalita-backend](https://github.com/Mobvite/vitalita-backend)

La documentación de Vitalita API se genera con OpenAPI nativo de ASP.NET Core y se publica con Scalar en [https://vitalita-api.onrender.com/scalar](https://vitalita-api.onrender.com/scalar). El documento [https://vitalita-api.onrender.com/openapi/v1.json](https://vitalita-api.onrender.com/openapi/v1.json) registra **45 rutas y 83 operaciones** organizadas en 22 tags. Las rutas siguen el formato `api/v1/<kebab-case-plural>`, el JSON usa `camelCase`, los enums viajan como texto y los errores se devuelven como `application/problem+json`. Salvo el registro, el inicio de sesión, la consulta del catálogo de planes y el health check, todas las operaciones requieren `Authorization: Bearer <token>`.

##### Interacción con Scalar

Las capturas se tomaron el 02/12/2026 sobre la API desplegada en Render, con la cuenta de demostración `prueba@vitalita.pe` (rol Caregiver) y su adulto mayor de muestra. Solo se ejecutaron consultas de lectura; no se crearon ni modificaron datos. En las capturas se cubrió la contraseña y se ocultó el token JWT.

![Scalar overview](assets/images/sprint-04/scalar-overview.png)

_Figura 83. Vista general de Vitalita API en Scalar, con el documento OpenAPI 3.1.1, el servidor de Render, el esquema Bearer y los 22 tags en la barra lateral._

![Scalar sign-in](assets/images/sprint-04/scalar-sign-in.png)

_Figura 84. `POST /api/v1/authentication/sign-in` ejecutado desde el cliente de Scalar: la API responde `200 OK` con el id, el correo, el rol, el estado y el token del usuario (contraseña cubierta y token oculto)._

![Scalar bearer token](assets/images/sprint-04/scalar-bearer-token.png)

_Figura 85. El token obtenido se coloca en el campo Bearer Token de Scalar, que lo envía en la cabecera `Authorization` de las siguientes solicitudes._

![Scalar 403 example](assets/images/sprint-04/scalar-forbidden.png)

_Figura 86. Ejemplo de error: `GET /api/v1/older-adults` sin filtros está reservado a administradores, por lo que la API responde `403 Forbidden` con un cuerpo `application/problem+json` y el mensaje localizado._

![Scalar caregiver profile](assets/images/sprint-04/scalar-caregiver-profile.png)

_Figura 87. `GET /api/v1/caregiver-profiles?userId=60002` devuelve el perfil de cuidadora del usuario autenticado, cuyo id se usa para consultar sus adultos mayores._

![Scalar older adults](assets/images/sprint-04/scalar-older-adults.png)

_Figura 88. `GET /api/v1/older-adults?caregiverId=30001` devuelve los adultos mayores a cargo de la cuidadora, con sus datos de salud y su contacto de emergencia._

![Scalar vital signs](assets/images/sprint-04/scalar-vital-signs.png)

_Figura 89. `GET /api/v1/vital-signs?olderAdultId=1` devuelve los signos vitales del adulto mayor: frecuencia cardiaca y presión arterial con su valor diastólico._

![Scalar medical exams](assets/images/sprint-04/scalar-medical-exams.png)

_Figura 90. `GET /api/v1/medical-exams?olderAdultId=1` devuelve los exámenes del adulto mayor con su categoría, fecha, resultado y estado._

![Scalar reminders](assets/images/sprint-04/scalar-reminders.png)

_Figura 91. `GET /api/v1/reminders?olderAdultId=1` (Planning) devuelve los recordatorios pendientes de medicación y de cita, ordenados por fecha._

![Scalar exam evidences](assets/images/sprint-04/scalar-exam-evidences.png)

_Figura 92. `GET /api/v1/exam-evidences?examId=60001` (Asset Management) devuelve la evidencia vinculada al examen y el archivo clínico que la respalda._

![Scalar plans](assets/images/sprint-04/scalar-plans.png)

_Figura 93. `GET /api/v1/plans` (Subscriptions) es público y devuelve el catálogo de planes con su precio, periodo de facturación y límites._

##### Endpoints por bounded context

La tabla se obtuvo del documento OpenAPI publicado. La columna Sintaxis de llamada muestra el verbo, la ruta y, en las consultas, el filtro principal; Parámetros distingue los de ruta (path), de consulta (query) y el cuerpo (body) con el nombre del recurso y sus campos; Response indica el código y el recurso devuelto en caso de éxito, seguido de los códigos de error documentados.

| Bounded context  | Verbo  | Sintaxis de llamada                                                  | Parámetros                                                                                                                                                                                          | Response                                                                       | Explicación                                                                                                    |
| ---------------- | ------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------- |
| IAM              | POST   | `POST /api/v1/authentication/sign-up`                                | Body: `SignUpResource` (email, password, role)                                                                                                                                                      | `201` `UserResource`; errores 400, 409, 500                                    | Registra una cuenta de cuidadora o de familiar.                                                                |
| IAM              | POST   | `POST /api/v1/authentication/sign-in`                                | Body: `SignInResource` (email, password)                                                                                                                                                            | `200` `AuthenticatedUserResource`; errores 400, 401                            | Autentica con correo y contraseña y devuelve el usuario y su JWT.                                              |
| IAM              | GET    | `GET /api/v1/authentication/me`                                      | —                                                                                                                                                                                                   | `200` `UserResource`; errores 401                                              | Devuelve el usuario asociado al token.                                                                         |
| IAM              | POST   | `POST /api/v1/authentication/refresh`                                | —                                                                                                                                                                                                   | `200` `AuthenticatedUserResource`; errores 401                                 | Emite un token nuevo a partir de uno vigente.                                                                  |
| IAM              | GET    | `GET /api/v1/users?email={email}`                                    | Query: `email`                                                                                                                                                                                      | `200` `UserResource[]`; errores 400, 401, 403                                  | Busca un usuario por correo o lista todos los usuarios (administradores).                                      |
| IAM              | POST   | `POST /api/v1/users`                                                 | Body: `CreateUserResource` (email, password, role)                                                                                                                                                  | `201` `UserResource`; errores 400, 401, 403, 409, 500                          | Crea un usuario (solo administradores).                                                                        |
| IAM              | GET    | `GET /api/v1/users/{id}`                                             | Path: `id`                                                                                                                                                                                          | `200` `UserResource`; errores 401, 403, 404                                    | Devuelve un usuario.                                                                                           |
| IAM              | PUT    | `PUT /api/v1/users/{id}`                                             | Path: `id`; Body: `UpdateUserResource` (email, role, status, password)                                                                                                                              | `200` `UserResource`; errores 400, 401, 403, 404, 409, 500                     | Actualiza un usuario.                                                                                          |
| IAM              | DELETE | `DELETE /api/v1/users/{id}`                                          | Path: `id`                                                                                                                                                                                          | `204` sin contenido; errores 401, 403, 404, 409                                | Desactiva lógicamente un usuario (solo administradores).                                                       |
| Profiles         | GET    | `GET /api/v1/caregiver-profiles?userId={userId}`                     | Query: `userId`                                                                                                                                                                                     | `200` `CaregiverProfileResource[]`; errores 400, 401, 403                      | Con `userId`, devuelve el perfil de cuidadora de ese usuario; sin filtros, solo administradores.               |
| Profiles         | POST   | `POST /api/v1/caregiver-profiles`                                    | Body: `SaveCaregiverProfileResource` (userId, firstName, lastName, phoneNumber, professionalTitle, bio, photoUrl, certifications)                                                                   | `201` `CaregiverProfileResource`; errores 400, 401, 403, 409, 500              | Crea el perfil de cuidadora del usuario.                                                                       |
| Profiles         | GET    | `GET /api/v1/caregiver-profiles/{id}`                                | Path: `id`                                                                                                                                                                                          | `200` `CaregiverProfileResource`; errores 401, 403, 404                        | Devuelve un perfil de cuidadora.                                                                               |
| Profiles         | PUT    | `PUT /api/v1/caregiver-profiles/{id}`                                | Path: `id`; Body: `SaveCaregiverProfileResource` (userId, firstName, lastName, phoneNumber, professionalTitle, bio, photoUrl, certifications)                                                       | `200` `CaregiverProfileResource`; errores 400, 401, 403, 404, 409, 500         | Actualiza los datos del perfil de cuidadora.                                                                   |
| Profiles         | GET    | `GET /api/v1/family-access?invitationCode={invitationCode}`          | Query: `invitationCode`, `olderAdultId`, `familyMemberId`, `status`                                                                                                                                 | `200` `FamilyAccessResource[]`; errores 400, 401, 403                          | Busca una invitación por código o lista los accesos familiares de un adulto mayor.                             |
| Profiles         | POST   | `POST /api/v1/family-access`                                         | Body: `CreateFamilyAccessResource` (olderAdultId, invitedEmail, relationship)                                                                                                                       | `201` `FamilyAccessResource`; errores 400, 401, 403, 409, 500                  | Genera una invitación de acceso de solo lectura para un familiar.                                              |
| Profiles         | GET    | `GET /api/v1/family-access/{id}`                                     | Path: `id`                                                                                                                                                                                          | `200` `FamilyAccessResource`; errores 401, 403, 404                            | Devuelve un acceso familiar.                                                                                   |
| Profiles         | PUT    | `PUT /api/v1/family-access/{id}`                                     | Path: `id`; Body: `UpdateFamilyAccessResource` (status, familyMemberId, relationship)                                                                                                               | `200` `FamilyAccessResource`; errores 400, 401, 403, 404, 409, 500             | Acepta, revoca o actualiza un acceso familiar.                                                                 |
| Profiles         | GET    | `GET /api/v1/family-member-profiles?id={id}`                         | Query: `id`, `userId`                                                                                                                                                                               | `200` `FamilyMemberProfileResource[]`; errores 400, 401, 403                   | Con `userId`, devuelve el perfil de familiar de ese usuario.                                                   |
| Profiles         | POST   | `POST /api/v1/family-member-profiles`                                | Body: `SaveFamilyMemberProfileResource` (userId, firstName, lastName, phoneNumber, photoUrl)                                                                                                        | `201` `FamilyMemberProfileResource`; errores 400, 401, 403, 409, 500           | Crea el perfil de familiar del usuario.                                                                        |
| Profiles         | GET    | `GET /api/v1/family-member-profiles/{id}`                            | Path: `id`                                                                                                                                                                                          | `200` `FamilyMemberProfileResource`; errores 401, 403, 404                     | Devuelve un perfil de familiar.                                                                                |
| Profiles         | PUT    | `PUT /api/v1/family-member-profiles/{id}`                            | Path: `id`; Body: `SaveFamilyMemberProfileResource` (userId, firstName, lastName, phoneNumber, photoUrl)                                                                                            | `200` `FamilyMemberProfileResource`; errores 400, 401, 403, 404, 409, 500      | Actualiza el perfil de familiar, incluida su foto.                                                             |
| Profiles         | GET    | `GET /api/v1/older-adults?id={id}`                                   | Query: `id`, `caregiverId`                                                                                                                                                                          | `200` `OlderAdultResource[]`; errores 400, 401, 403                            | Con `caregiverId` o `id`, lista los adultos mayores que el usuario puede leer.                                 |
| Profiles         | POST   | `POST /api/v1/older-adults`                                          | Body: `SaveOlderAdultResource` (caregiverId, firstName, lastName, birthDate, documentNumber, bloodType, allergies, chronicConditions, emergencyContact, observations, status, photoUrl)             | `201` `OlderAdultResource`; errores 400, 401, 403, 500                         | Registra un adulto mayor a cargo de la cuidadora, dentro del límite del plan.                                  |
| Profiles         | GET    | `GET /api/v1/older-adults/{id}`                                      | Path: `id`                                                                                                                                                                                          | `200` `OlderAdultResource`; errores 401, 403, 404                              | Devuelve un adulto mayor.                                                                                      |
| Profiles         | PUT    | `PUT /api/v1/older-adults/{id}`                                      | Path: `id`; Body: `SaveOlderAdultResource` (caregiverId, firstName, lastName, birthDate, documentNumber, bloodType, allergies, chronicConditions, emergencyContact, observations, status, photoUrl) | `200` `OlderAdultResource`; errores 400, 401, 403, 404, 409, 500               | Actualiza los datos de salud y el contacto de emergencia.                                                      |
| Monitoring       | GET    | `GET /api/v1/care-activities?olderAdultId={olderAdultId}`            | Query: `olderAdultId`, `activityType`                                                                                                                                                               | `200` `CareActivityResource[]`; errores 400, 401, 403                          | Lista las actividades de cuidado de un adulto mayor.                                                           |
| Monitoring       | POST   | `POST /api/v1/care-activities`                                       | Body: `SaveCareActivityResource` (olderAdultId, activityType, description, performedAt, completed)                                                                                                  | `201` `CareActivityResource`; errores 400, 401, 403, 409, 500                  | Registra una actividad de cuidado (terapia, alimentación, síntoma u otra).                                     |
| Monitoring       | GET    | `GET /api/v1/care-activities/{id}`                                   | Path: `id`                                                                                                                                                                                          | `200` `CareActivityResource`; errores 401, 403, 404                            | Devuelve una actividad de cuidado.                                                                             |
| Monitoring       | PUT    | `PUT /api/v1/care-activities/{id}`                                   | Path: `id`; Body: `SaveCareActivityResource` (olderAdultId, activityType, description, performedAt, completed)                                                                                      | `200` `CareActivityResource`; errores 400, 401, 403, 404, 409, 500             | Actualiza una actividad de cuidado.                                                                            |
| Monitoring       | GET    | `GET /api/v1/daily-reports?olderAdultId={olderAdultId}`              | Query: `olderAdultId`                                                                                                                                                                               | `200` `DailyReportResource[]`; errores 400, 401, 403                           | Lista los reportes diarios de un adulto mayor.                                                                 |
| Monitoring       | POST   | `POST /api/v1/daily-reports`                                         | Body: `SaveDailyReportResource` (olderAdultId, reportDate, mood, generalCondition, observations)                                                                                                    | `201` `DailyReportResource`; errores 400, 401, 403, 500                        | Registra el reporte diario con estado de ánimo, condición y observaciones.                                     |
| Monitoring       | GET    | `GET /api/v1/daily-reports/{id}`                                     | Path: `id`                                                                                                                                                                                          | `200` `DailyReportResource`; errores 401, 403, 404                             | Devuelve un reporte diario.                                                                                    |
| Monitoring       | PUT    | `PUT /api/v1/daily-reports/{id}`                                     | Path: `id`; Body: `SaveDailyReportResource` (olderAdultId, reportDate, mood, generalCondition, observations)                                                                                        | `200` `DailyReportResource`; errores 400, 401, 403, 404, 409, 500              | Actualiza un reporte diario.                                                                                   |
| Monitoring       | GET    | `GET /api/v1/medical-appointments?olderAdultId={olderAdultId}`       | Query: `olderAdultId`, `status`                                                                                                                                                                     | `200` `MedicalAppointmentResource[]`; errores 400, 401, 403                    | Lista las citas médicas de un adulto mayor.                                                                    |
| Monitoring       | POST   | `POST /api/v1/medical-appointments`                                  | Body: `SaveMedicalAppointmentResource` (olderAdultId, specialty, scheduledAt, status, doctorName, location, result, observations)                                                                   | `201` `MedicalAppointmentResource`; errores 400, 401, 403, 409, 500            | Registra una cita médica.                                                                                      |
| Monitoring       | GET    | `GET /api/v1/medical-appointments/{id}`                              | Path: `id`                                                                                                                                                                                          | `200` `MedicalAppointmentResource`; errores 401, 403, 404                      | Devuelve una cita médica.                                                                                      |
| Monitoring       | PUT    | `PUT /api/v1/medical-appointments/{id}`                              | Path: `id`; Body: `SaveMedicalAppointmentResource` (olderAdultId, specialty, scheduledAt, status, doctorName, location, result, observations)                                                       | `200` `MedicalAppointmentResource`; errores 400, 401, 403, 404, 409, 500       | Actualiza, completa o cancela una cita médica.                                                                 |
| Monitoring       | GET    | `GET /api/v1/medical-exams?olderAdultId={olderAdultId}`              | Query: `olderAdultId`, `category`, `status`                                                                                                                                                         | `200` `MedicalExamResource[]`; errores 400, 401, 403                           | Lista los exámenes de un adulto mayor; admite filtros por categoría y estado.                                  |
| Monitoring       | POST   | `POST /api/v1/medical-exams`                                         | Body: `SaveMedicalExamResource` (olderAdultId, examType, category, performedAt, status, resultSummary)                                                                                              | `201` `MedicalExamResource`; errores 400, 401, 403, 409, 500                   | Registra un examen médico.                                                                                     |
| Monitoring       | GET    | `GET /api/v1/medical-exams/{id}`                                     | Path: `id`                                                                                                                                                                                          | `200` `MedicalExamResource`; errores 401, 403, 404                             | Devuelve un examen médico.                                                                                     |
| Monitoring       | PUT    | `PUT /api/v1/medical-exams/{id}`                                     | Path: `id`; Body: `SaveMedicalExamResource` (olderAdultId, examType, category, performedAt, status, resultSummary)                                                                                  | `200` `MedicalExamResource`; errores 400, 401, 403, 404, 409, 500              | Actualiza un examen o registra su resultado.                                                                   |
| Monitoring       | GET    | `GET /api/v1/medication-administrations?olderAdultId={olderAdultId}` | Query: `olderAdultId`, `medicationId`                                                                                                                                                               | `200` `MedicationAdministrationResource[]`; errores 400, 401, 403              | Lista las dosis administradas u omitidas.                                                                      |
| Monitoring       | POST   | `POST /api/v1/medication-administrations`                            | Body: `SaveMedicationAdministrationResource` (medicationId, olderAdultId, scheduledTime, administeredAt, status, dosageGiven)                                                                       | `201` `MedicationAdministrationResource`; errores 400, 401, 403, 409, 500      | Registra una dosis; la misma dosis dos veces devuelve 409.                                                     |
| Monitoring       | GET    | `GET /api/v1/medication-administrations/{id}`                        | Path: `id`                                                                                                                                                                                          | `200` `MedicationAdministrationResource`; errores 401, 403, 404                | Devuelve una dosis registrada.                                                                                 |
| Monitoring       | PUT    | `PUT /api/v1/medication-administrations/{id}`                        | Path: `id`; Body: `SaveMedicationAdministrationResource` (medicationId, olderAdultId, scheduledTime, administeredAt, status, dosageGiven)                                                           | `200` `MedicationAdministrationResource`; errores 400, 401, 403, 404, 409, 500 | Actualiza el estado de una dosis.                                                                              |
| Monitoring       | GET    | `GET /api/v1/medications?olderAdultId={olderAdultId}`                | Query: `olderAdultId`, `active`                                                                                                                                                                     | `200` `MedicationResource[]`; errores 400, 401, 403                            | Lista los medicamentos de un adulto mayor.                                                                     |
| Monitoring       | POST   | `POST /api/v1/medications`                                           | Body: `SaveMedicationResource` (olderAdultId, name, dosage, scheduleTimes, frequency, instructions, active)                                                                                         | `201` `MedicationResource`; errores 400, 401, 403, 500                         | Registra un medicamento con su dosis y horarios.                                                               |
| Monitoring       | GET    | `GET /api/v1/medications/{id}`                                       | Path: `id`                                                                                                                                                                                          | `200` `MedicationResource`; errores 401, 403, 404                              | Devuelve un medicamento.                                                                                       |
| Monitoring       | PUT    | `PUT /api/v1/medications/{id}`                                       | Path: `id`; Body: `SaveMedicationResource` (olderAdultId, name, dosage, scheduleTimes, frequency, instructions, active)                                                                             | `200` `MedicationResource`; errores 400, 401, 403, 404, 409, 500               | Actualiza o desactiva un medicamento.                                                                          |
| Monitoring       | GET    | `GET /api/v1/vital-signs?olderAdultId={olderAdultId}`                | Query: `olderAdultId`                                                                                                                                                                               | `200` `VitalSignResource[]`; errores 400, 401, 403                             | Lista los signos vitales de un adulto mayor.                                                                   |
| Monitoring       | POST   | `POST /api/v1/vital-signs`                                           | Body: `SaveVitalSignResource` (olderAdultId, type, value, secondaryValue, measuredAt)                                                                                                               | `201` `VitalSignResource`; errores 400, 401, 403, 500                          | Registra un signo vital validando su rango; la presión requiere el valor diastólico.                           |
| Monitoring       | GET    | `GET /api/v1/vital-signs/{id}`                                       | Path: `id`                                                                                                                                                                                          | `200` `VitalSignResource`; errores 401, 403, 404                               | Devuelve un signo vital.                                                                                       |
| Monitoring       | PUT    | `PUT /api/v1/vital-signs/{id}`                                       | Path: `id`; Body: `SaveVitalSignResource` (olderAdultId, type, value, secondaryValue, measuredAt)                                                                                                   | `200` `VitalSignResource`; errores 400, 401, 403, 404, 409, 500                | Corrige un signo vital registrado.                                                                             |
| Planning         | GET    | `GET /api/v1/notifications?recipientUserId={recipientUserId}`        | Query: `recipientUserId`, `status`                                                                                                                                                                  | `200` `NotificationResource[]`; errores 400, 401, 403                          | Lista las notificaciones de un usuario, de la más reciente a la más antigua.                                   |
| Planning         | POST   | `POST /api/v1/notifications`                                         | Body: `CreateNotificationResource` (recipientUserId, olderAdultId, type, title, message)                                                                                                            | `201` `NotificationResource`; errores 400, 401, 403, 500                       | Envía una notificación a un usuario.                                                                           |
| Planning         | GET    | `GET /api/v1/notifications/{id}`                                     | Path: `id`                                                                                                                                                                                          | `200` `NotificationResource`; errores 401, 403, 404                            | Devuelve una notificación.                                                                                     |
| Planning         | PUT    | `PUT /api/v1/notifications/{id}`                                     | Path: `id`; Body: `UpdateNotificationResource` (status)                                                                                                                                             | `200` `NotificationResource`; errores 400, 401, 403, 404, 409, 500             | Marca una notificación como leída.                                                                             |
| Planning         | GET    | `GET /api/v1/reminders?olderAdultId={olderAdultId}`                  | Query: `olderAdultId`, `status`, `type`                                                                                                                                                             | `200` `ReminderResource[]`; errores 400, 401, 403                              | Lista los recordatorios de un adulto mayor ordenados por fecha.                                                |
| Planning         | POST   | `POST /api/v1/reminders`                                             | Body: `SaveReminderResource` (olderAdultId, type, message, scheduledAt, status, relatedRecordId)                                                                                                    | `201` `ReminderResource`; errores 400, 401, 403, 500                           | Programa un recordatorio de medicación, cita o actividad.                                                      |
| Planning         | GET    | `GET /api/v1/reminders/{id}`                                         | Path: `id`                                                                                                                                                                                          | `200` `ReminderResource`; errores 401, 403, 404                                | Devuelve un recordatorio.                                                                                      |
| Planning         | PUT    | `PUT /api/v1/reminders/{id}`                                         | Path: `id`; Body: `SaveReminderResource` (olderAdultId, type, message, scheduledAt, status, relatedRecordId)                                                                                        | `200` `ReminderResource`; errores 400, 401, 403, 404, 409, 500                 | Actualiza, marca como revisado o cancela un recordatorio.                                                      |
| Asset Management | GET    | `GET /api/v1/clinical-assets?olderAdultId={olderAdultId}`            | Query: `olderAdultId`, `assetType`                                                                                                                                                                  | `200` `ClinicalAssetResource[]`; errores 400, 401, 403                         | Lista los archivos clínicos de un adulto mayor.                                                                |
| Asset Management | POST   | `POST /api/v1/clinical-assets`                                       | Body: `SaveClinicalAssetResource` (olderAdultId, fileName, storageUrl, contentType, assetType)                                                                                                      | `201` `ClinicalAssetResource`; errores 400, 401, 403, 415, 500                 | Registra un archivo clínico (imagen o PDF).                                                                    |
| Asset Management | GET    | `GET /api/v1/clinical-assets/{id}`                                   | Path: `id`                                                                                                                                                                                          | `200` `ClinicalAssetResource`; errores 401, 403, 404                           | Devuelve un archivo clínico.                                                                                   |
| Asset Management | PUT    | `PUT /api/v1/clinical-assets/{id}`                                   | Path: `id`; Body: `SaveClinicalAssetResource` (olderAdultId, fileName, storageUrl, contentType, assetType)                                                                                          | `200` `ClinicalAssetResource`; errores 400, 401, 403, 404, 409, 415, 500       | Actualiza los datos de un archivo clínico.                                                                     |
| Asset Management | GET    | `GET /api/v1/emergency-reports?olderAdultId={olderAdultId}`          | Query: `olderAdultId`, `status`                                                                                                                                                                     | `200` `EmergencyReportResource[]`; errores 400, 401, 403                       | Lista los reportes de emergencia de un adulto mayor.                                                           |
| Asset Management | POST   | `POST /api/v1/emergency-reports`                                     | Body: `SaveEmergencyReportResource` (olderAdultId, status, fileUrl)                                                                                                                                 | `201` `EmergencyReportResource`; errores 400, 401, 403, 500                    | Registra un reporte de emergencia.                                                                             |
| Asset Management | GET    | `GET /api/v1/emergency-reports/{id}`                                 | Path: `id`                                                                                                                                                                                          | `200` `EmergencyReportResource`; errores 401, 403, 404                         | Devuelve un reporte de emergencia.                                                                             |
| Asset Management | PUT    | `PUT /api/v1/emergency-reports/{id}`                                 | Path: `id`; Body: `SaveEmergencyReportResource` (olderAdultId, status, fileUrl)                                                                                                                     | `200` `EmergencyReportResource`; errores 400, 401, 403, 404, 409, 500          | Actualiza un reporte de emergencia.                                                                            |
| Asset Management | GET    | `GET /api/v1/exam-evidences?examId={examId}`                         | Query: `examId`                                                                                                                                                                                     | `200` `ExamEvidenceResource[]`; errores 400, 401, 403                          | Con `examId`, lista las evidencias de esos exámenes.                                                           |
| Asset Management | POST   | `POST /api/v1/exam-evidences`                                        | Body: `SaveExamEvidenceResource` (examId, assetId, description)                                                                                                                                     | `201` `ExamEvidenceResource`; errores 400, 401, 403, 409, 500                  | Vincula un archivo clínico a un examen como evidencia.                                                         |
| Asset Management | GET    | `GET /api/v1/exam-evidences/{id}`                                    | Path: `id`                                                                                                                                                                                          | `200` `ExamEvidenceResource`; errores 401, 403, 404                            | Devuelve una evidencia de examen.                                                                              |
| Asset Management | PUT    | `PUT /api/v1/exam-evidences/{id}`                                    | Path: `id`; Body: `SaveExamEvidenceResource` (examId, assetId, description)                                                                                                                         | `200` `ExamEvidenceResource`; errores 400, 401, 403, 404, 409, 500             | Actualiza la descripción de una evidencia.                                                                     |
| Subscriptions    | GET    | `GET /api/v1/payments?subscriptionId={subscriptionId}`               | Query: `subscriptionId`                                                                                                                                                                             | `200` `PaymentResource[]`; errores 400, 401, 403                               | Lista los pagos de las suscripciones del usuario autenticado.                                                  |
| Subscriptions    | POST   | `POST /api/v1/payments`                                              | Body: `CreatePaymentResource` (subscriptionId, paymentMethod, token)                                                                                                                                | `201` `PaymentResource`; errores 400, 401, 402, 403, 409, 500, 502             | Cobra una suscripción pendiente con el token de tarjeta generado por Culqi; el monto se calcula desde el plan. |
| Subscriptions    | GET    | `GET /api/v1/payments/{id}`                                          | Path: `id`                                                                                                                                                                                          | `200` `PaymentResource`; errores 401, 403, 404                                 | Devuelve un pago del usuario.                                                                                  |
| Subscriptions    | GET    | `GET /api/v1/plans?active={active}`                                  | Query: `active`                                                                                                                                                                                     | `200` `PlanResource[]`; errores 400                                            | Lista el catálogo público de planes con precios y límites.                                                     |
| Subscriptions    | GET    | `GET /api/v1/plans/{id}`                                             | Path: `id`                                                                                                                                                                                          | `200` `PlanResource`; errores 404                                              | Devuelve un plan del catálogo.                                                                                 |
| Subscriptions    | GET    | `GET /api/v1/subscriptions?userId={userId}`                          | Query: `userId`                                                                                                                                                                                     | `200` `SubscriptionResource[]`; errores 400, 401, 403                          | Lista las suscripciones del usuario autenticado.                                                               |
| Subscriptions    | POST   | `POST /api/v1/subscriptions`                                         | Body: `CreateSubscriptionResource` (planId, userId)                                                                                                                                                 | `201` `SubscriptionResource`; errores 400, 401, 403, 404, 409, 500             | Crea una suscripción pendiente de pago al plan indicado.                                                       |
| Subscriptions    | GET    | `GET /api/v1/subscriptions/{id}`                                     | Path: `id`                                                                                                                                                                                          | `200` `SubscriptionResource`; errores 401, 403, 404                            | Devuelve una suscripción del usuario.                                                                          |
| Subscriptions    | PUT    | `PUT /api/v1/subscriptions/{id}`                                     | Path: `id`; Body: `UpdateSubscriptionResource` (status, userId, planId)                                                                                                                             | `200` `SubscriptionResource`; errores 400, 401, 403, 404, 409, 500             | Cancela una suscripción del usuario.                                                                           |
| Shared           | GET    | `GET /health`                                                        | —                                                                                                                                                                                                   | `200` `HealthResource`                                                         | Indica si el servicio está disponible.                                                                         |

##### Ejemplos de request y response

Cada bounded context se ilustra con una solicitud real ejecutada desde Scalar y su respuesta.

**IAM — iniciar sesión**

```http
POST /api/v1/authentication/sign-in
Content-Type: application/json

{
  "email": "prueba@vitalita.pe",
  "password": "********"
}
```

Response `200`:

```json
{
  "id": 60002,
  "email": "prueba@vitalita.pe",
  "role": "Caregiver",
  "status": "Active",
  "token": "eyJhbGciOiJI…[token oculto]"
}
```

La API valida las credenciales y devuelve el usuario con su JWT, que se envía después como `Authorization: Bearer <token>`. El token se renueva con `POST /api/v1/authentication/refresh`.

**Profiles — adultos mayores de la cuidadora**

```http
GET /api/v1/older-adults?caregiverId=30001
Authorization: Bearer <token>
```

Response `200`:

```json
[
  {
    "id": 1,
    "caregiverId": 30001,
    "firstName": "Rosa",
    "lastName": "Demo",
    "birthDate": "1948-03-09",
    "documentNumber": "",
    "bloodType": "",
    "allergies": [],
    "chronicConditions": [],
    "emergencyContact": {
      "name": "Lucía Demo",
      "phoneNumber": "999888777",
      "relationship": "Son"
    },
    "observations": "",
    "status": "Active",
    "photoUrl": ""
  }
]
```

Solo se devuelven los adultos mayores del perfil de la propia cuidadora; con otro `caregiverId` la respuesta es `403`.

**Monitoring — signos vitales**

```http
GET /api/v1/vital-signs?olderAdultId=1
Authorization: Bearer <token>
```

Response `200`:

```json
[
  {
    "id": 1,
    "olderAdultId": 1,
    "type": "HeartRate",
    "value": 72,
    "secondaryValue": null,
    "unit": "bpm",
    "measuredAt": "2026-11-27T00:49:36.763Z"
  },
  {
    "id": 2,
    "olderAdultId": 1,
    "type": "BloodPressure",
    "value": 130,
    "secondaryValue": 85,
    "unit": "mmHg",
    "measuredAt": "2026-11-27T00:49:36.763Z"
  }
]
```

La unidad se deriva del tipo de signo vital y la presión arterial conserva el valor diastólico en `secondaryValue`.

**Planning — recordatorios**

```http
GET /api/v1/reminders?olderAdultId=1
Authorization: Bearer <token>
```

Response `200`:

```json
[
  {
    "id": 60002,
    "olderAdultId": 1,
    "userId": 60002,
    "relatedRecordId": null,
    "type": "Medication",
    "message": "Dar Losartán 50 mg con el desayuno",
    "scheduledAt": "2026-12-03T13:00:00Z",
    "status": "Pending",
    "reviewedAt": null
  },
  {
    "id": 60001,
    "olderAdultId": 1,
    "userId": 60002,
    "relatedRecordId": 60001,
    "type": "Appointment",
    "message": "Geriatría",
    "scheduledAt": "2026-12-08T14:00:00Z",
    "status": "Pending",
    "reviewedAt": null
  }
]
```

Los recordatorios se ordenan por `scheduledAt`; `relatedRecordId` enlaza el recordatorio de cita con la cita médica correspondiente.

**Asset Management — evidencias de un examen**

```http
GET /api/v1/exam-evidences?examId=60001
Authorization: Bearer <token>
```

Response `200`:

```json
[
  {
    "id": 30001,
    "examId": 60001,
    "assetId": 30001,
    "description": "Resultado de laboratorio – ejemplo de demostración"
  }
]
```

La evidencia vincula el examen con el archivo clínico (`assetId`) cargado por la cuidadora.

**Subscriptions — catálogo de planes**

```http
GET /api/v1/plans
```

Response `200` (se muestran 2 de 5 elementos):

```json
[
  {
    "id": 1,
    "name": "Freemium",
    "type": "Freemium",
    "price": 0.0,
    "billingPeriod": "Monthly",
    "maxOlderAdults": 1,
    "maxFamilyMembers": 2,
    "maxStorageMb": 100,
    "pdfExport": false,
    "emailReminders": false,
    "active": true
  },
  {
    "id": 2,
    "name": "Pro",
    "type": "Pro",
    "price": 19.9,
    "billingPeriod": "Monthly",
    "maxOlderAdults": 3,
    "maxFamilyMembers": 5,
    "maxStorageMb": 2048,
    "pdfExport": true,
    "emailReminders": true,
    "active": true
  }
]
```

El catálogo es público y precarga los cinco planes (Freemium, Pro y Agencia en periodo mensual o anual); cada plan define su precio, su periodo de facturación y sus límites de adultos mayores, familiares y almacenamiento.

**Error — consulta no autorizada**

```http
GET /api/v1/older-adults
Authorization: Bearer <token>
```

Response `403`:

```json
{
  "type": "https://tools.ietf.org/html/rfc9110#section-15.5.4",
  "title": "No tienes acceso a este recurso.",
  "status": 403,
  "traceId": "00-f2138570d51a85754043fd8d473906ab-c84eee171e246fd9-00",
  "message": "No tienes acceso a este recurso."
}
```

Las listas sin filtros están reservadas a administradores; la API responde con `application/problem+json` y un mensaje en español.

##### Commits de documentación del Sprint 4

Commits de `Mobvite/vitalita-backend` (rama `develop`, desde el 26/11/2026) relacionados con la documentación OpenAPI y Scalar, obtenidos con `git log`.

| Commit                                                                | Autor Git    | Fecha      | Mensaje                                                                            | Archivos de documentación                                         |
| --------------------------------------------------------------------- | ------------ | ---------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| [823cfa5](https://github.com/Mobvite/vitalita-backend/commit/823cfa5) | `Alice-keys` | 27/11/2026 | `docs(subscriptions): document endpoints and culqi secret key`                     | README.md, endpoints.md                                           |
| [53e273e](https://github.com/Mobvite/vitalita-backend/commit/53e273e) | `Alice-keys` | 28/11/2026 | `refactor(shared): replace swagger ui with scalar api reference`                   | Program.cs, Vitalita.API.http                                     |
| [822cd1c](https://github.com/Mobvite/vitalita-backend/commit/822cd1c) | `Alice-keys` | 28/11/2026 | `test(shared): cover openapi document, security and scalar`                        | HealthAndDocsTests.cs (pruebas del documento OpenAPI y de Scalar) |
| [7e2874b](https://github.com/Mobvite/vitalita-backend/commit/7e2874b) | `Alice-keys` | 28/11/2026 | `docs(shared): point api documentation links to scalar`                            | CONTRIBUTING.md, README.md, architecture.md, endpoints.md         |
| [7cc3d22](https://github.com/Mobvite/vitalita-backend/commit/7cc3d22) | `Alice-keys` | 28/11/2026 | `fix(shared): stop documenting request bodies with the cancellation token comment` | Program.cs                                                        |
| [7b31608](https://github.com/Mobvite/vitalita-backend/commit/7b31608) | `Alice-keys` | 28/11/2026 | `docs(shared): clean up the http request file and add subscriptions`               | Vitalita.API.http                                                 |
| [bc9e7bc](https://github.com/Mobvite/vitalita-backend/commit/bc9e7bc) | `UPC-Skylar` | 02/12/2026 | `docs(shared): use title case for the new openapi tags`                            | Tags `[Tags]` de 7 controladores (Monitoring y Asset Management)  |

Además, los commits que incorporaron nuevos bounded contexts documentaron sus endpoints en OpenAPI y en `Vitalita.API.http`: [dae5528](https://github.com/Mobvite/vitalita-backend/commit/dae5528) (Subscriptions), [9ad0b35](https://github.com/Mobvite/vitalita-backend/commit/9ad0b35) (Monitoring), [ba9bfb5](https://github.com/Mobvite/vitalita-backend/commit/ba9bfb5) (Planning) y [5a521ea](https://github.com/Mobvite/vitalita-backend/commit/5a521ea) (Asset Management).

En el Sprint 4 se incorporaron los recursos de Subscriptions (Plans, Subscriptions y Payments), los recursos restantes de Monitoring (Medication Administrations, Medical Appointments, Medical Exams y Care Activities), Planning (Reminders y Notifications) y Asset Management (Clinical Assets, Exam Evidences y Emergency Reports).

#### 5.2.4.7. Software Deployment Evidence for Sprint Review

Los tres productos se publican desde la rama `main` de sus respectivos repositorios. El trabajo se integra primero en `develop` mediante pull requests y posteriormente se consolida mediante pull requests de release hacia `main`. Render permite reconstruir y publicar la Web Application y Vitalita API, mientras que GitHub Pages vuelve a publicar el Landing Page mediante su workflow de despliegue. Las evidencias recopiladas el 02/12/2026 incluyen las URL públicas y la configuración de los servicios desplegados.

| Producto        | Plataforma                                   | Rama   | Merge `develop` → `main` y despliegue manual desde Render    | URL final                                                                            |
| --------------- | -------------------------------------------- | ------ | ------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| Landing Page    | GitHub Pages                                 | `main` | Merge `develop` → `main` (workflow `pages-build-deployment`) | [https://mobvite.github.io/langing-page/](https://mobvite.github.io/langing-page/)   |
| Web Application | Render (sitio estático)                      | `main` | Merge `develop` → `main` (despliegue automático de Render)   | [https://vitalita-frontend.onrender.com](https://vitalita-frontend.onrender.com)     |
| Vitalita API    | Render (servicio web con Docker)             | `main` | Merge `develop` → `main` (despliegue automático de Render)   | [https://vitalita-api.onrender.com/api/v1](https://vitalita-api.onrender.com/api/v1) |
| Base de datos   | TiDB Cloud Starter, AWS Oregon (`us-west-2`) | —      | Migraciones aplicadas por Vitalita API al iniciar            | Instancia `vitalita`, compatible con MySQL y con SSL obligatorio                     |

##### Landing Page

El Landing Page es un sitio estático (HTML, CSS y JavaScript) publicado con GitHub Pages desde la raíz de la rama `main` de [Mobvite/langing-page](https://github.com/Mobvite/langing-page). Cada merge de `develop` hacia `main` ejecuta el workflow `pages-build-deployment` (build, report-build-status y deploy). No requiere variables de entorno; la versión de los archivos CSS y JavaScript se actualiza con un parámetro de caché (`?v=`) para que los navegadores descarguen la versión nueva. La última publicación corresponde al commit [`60b4530`](https://github.com/Mobvite/langing-page/commit/60b4530) del 02/12/2026, que incorpora el video About-the-Product final.

![Landing Page GitHub Pages deployment](assets/images/sprint-04/deploy-landing-deployments.png)

_Figura 94. Ejecución exitosa del workflow `pages-build-deployment` de GitHub Pages sobre la rama `main` del Landing Page (commit `60b4530`), con la URL publicada en el paso deploy._

![Landing Page About-the-Product video](assets/images/sprint-04/deploy-landing-video.png)

_Figura 95. Landing Page publicado en GitHub Pages, en la sección del video About-the-Product final._

##### Web Application

La Web Application (Vue 3 con Vite) se publica en Render como sitio estático desde la rama `main` de [Mobvite/vitalita-frontend](https://github.com/Mobvite/vitalita-frontend): Render ejecuta `npm ci --include=dev && npm run build` y publica el contenido generado por Vite en el directorio `dist`. La configuración de producción está en `.env.production`, sin secretos:

- `VITE_VITALITA_API_URL`: URL base de Vitalita API (`https://vitalita-api.onrender.com/api/v1`), junto con la ruta de cada recurso (`VITE_*_ENDPOINT_PATH`).
- Feature flags `VITE_FEATURE_MONITORING_EXTENDED`, `VITE_FEATURE_PLANNING` y `VITE_FEATURE_ASSET_MANAGEMENT`, activados en el Sprint 4 al publicarse esos recursos en la API.
- `VITE_CULQI_PUBLIC_KEY` (llave pública de prueba de Culqi; la llave secreta solo la usa la API), `VITE_CLOUDINARY_CLOUD_NAME` y `VITE_CLOUDINARY_UPLOAD_PRESET` para las fotos de evidencia, y `VITE_LANDING_PAGE_URL`.

El último release del Sprint es el pull request [#46](https://github.com/Mobvite/vitalita-frontend/pull/46), integrado en `main` con el merge [`04d4c7d`](https://github.com/Mobvite/vitalita-frontend/commit/04d4c7d) el 02/12/2026.

![Web Application on Render](assets/images/sprint-04/deploy-web-app.png)

_Figura 96. Web Application publicada en Render: pantalla de inicio de sesión con selección de perfil._

![Frontend release pull request](assets/images/sprint-04/deploy-frontend-release-pr.png)

_Figura 97. Pull request de release #46 de `develop` hacia `main` en `vitalita-frontend`, cuyo merge dispara el despliegue en Render._

##### Vitalita API

Vitalita API (ASP.NET Core sobre .NET 10) se publica en Render como servicio web a partir del `Dockerfile` de la raíz de [Mobvite/vitalita-backend](https://github.com/Mobvite/vitalita-backend): una imagen multi-stage que publica el proyecto con el SDK de .NET 10 y lo ejecuta con el runtime de ASP.NET Core como usuario no root, en HTTP por el puerto 8080 (`ASPNETCORE_ENVIRONMENT=Production`); Render termina TLS. En producción la configuración proviene solo de variables de entorno de Render, cuyos valores no se registran en el repositorio:

| Variable                                                          | Uso                                               |
| ----------------------------------------------------------------- | ------------------------------------------------- |
| `ConnectionStrings__DefaultConnection`                            | Cadena de conexión a TiDB Cloud (MySQL con SSL).  |
| `Authentication__Jwt__Secret`                                     | Secreto de firma de los JWT.                      |
| `Cors__AllowedOrigins__0`                                         | Origen permitido de la Web Application.           |
| `Authentication__Admin__Email`, `Authentication__Admin__Password` | Administrador inicial (opcional).                 |
| `Culqi__SecretKey`                                                | Llave secreta de prueba de Culqi para los cobros. |

Al iniciar, la API aplica las migraciones pendientes de Entity Framework Core sobre TiDB Cloud (`context.Database.Migrate()`). Al cierre del Sprint 4 la base de datos tiene nueve migraciones: `AddIamUsers`, `AddProfiles`, `AddMonitoring`, `AddSubscriptions`, `AddMonitoringRecords`, `AddPlanning`, `AddAssetManagement`, `AddOlderAdultPhoto` y `AddFamilyMemberPhoto`. El último release del Sprint es el pull request [#25](https://github.com/Mobvite/vitalita-backend/pull/25), integrado en `main` con el merge [`39e50d3`](https://github.com/Mobvite/vitalita-backend/commit/39e50d3) el 02/12/2026. Culqi opera en modo prueba: los cobros se procesan con tarjetas de prueba y no generan cargos reales.

![Vitalita API Scalar on Render](assets/images/sprint-04/deploy-api-scalar.png)

_Figura 98. Documentación de Vitalita API publicada con Scalar en Render._

![Vitalita API plans response](assets/images/sprint-04/deploy-api-plans.png)

_Figura 99. Respuesta pública de `GET /api/v1/plans` desde la API desplegada, con los cinco planes leídos de TiDB Cloud._

![Backend release pull request](assets/images/sprint-04/deploy-backend-release-pr.png)

_Figura 100. Pull request de release #25 de `develop` hacia `main` en `vitalita-backend`, cuyo merge dispara el despliegue en Render y la migración `AddFamilyMemberPhoto`._

| Recurso publicado | URL                                                                                                    |
| ----------------- | ------------------------------------------------------------------------------------------------------ |
| Health check      | [https://vitalita-api.onrender.com/health](https://vitalita-api.onrender.com/health)                   |
| Scalar            | [https://vitalita-api.onrender.com/scalar](https://vitalita-api.onrender.com/scalar)                   |
| OpenAPI JSON      | [https://vitalita-api.onrender.com/openapi/v1.json](https://vitalita-api.onrender.com/openapi/v1.json) |

##### Configuración en Render y TiDB Cloud

Durante el Sprint 4 se consolidó la infraestructura de
despliegue de Vitalita mediante Render para la publicación
de la Web Application y Vitalita API, y TiDB Cloud para
la persistencia de información.

**Panel de servicios de Render**

El panel principal de Render permite visualizar los dos
servicios correspondientes a Vitalita, ambos con estado
Deployed:

- `vitalita-frontend`: sitio estático que aloja la Web Application.
- `vitalita-api`: servicio web desplegado mediante Docker.

![Render Dashboard](assets/images/sprint-04/render-dashboard.jpg)

_Evidencia adicional de despliegue 1. Panel de Render con los servicios del frontend y backend desplegados correctamente._

**Historial de despliegues de Vitalita API**

El historial de eventos de Render registra los despliegues
realizados sobre la rama `main` del repositorio
`Mobvite/vitalita-backend`.

El último despliegue mostrado corresponde al commit
`39e50d3`, asociado al pull request #25, publicado
correctamente el 2 de diciembre de 2026 y disponible
en estado Live.

![Render API Events](assets/images/sprint-04/render-api-events.jpg)

_Evidencia adicional de despliegue 2. Historial de eventos de Vitalita API con el último despliegue en estado Live._

**Configuración de variables de entorno**

Vitalita API utiliza variables de entorno configuradas
directamente en Render para gestionar los parámetros de
autenticación, la firma de tokens JWT, la conexión con
TiDB Cloud, los orígenes permitidos mediante CORS y la
integración con la pasarela de pagos Culqi.

Por motivos de seguridad, los valores de las variables
de entorno se mantienen ocultos en las evidencias
presentadas.

![Render API Environment](assets/images/sprint-04/render-api-environment.jpg)

_Evidencia adicional de despliegue 3. Configuración de variables de entorno del backend con sus valores ocultos._

**Configuración de la Web Application**

La Web Application se encuentra configurada en Render
como un sitio estático vinculado al repositorio
`Mobvite/vitalita-frontend`, utilizando la rama `main`
como fuente de construcción y publicación.

| Parámetro           | Configuración                           |
| ------------------- | --------------------------------------- |
| Nombre del servicio | vitalita-frontend                       |
| Tipo de servicio    | Static Site                             |
| Repositorio         | Mobvite/vitalita-frontend               |
| Rama                | main                                    |
| Build Command       | `npm ci --include=dev && npm run build` |
| Publish Directory   | `dist`                                  |

El comando de construcción instala las dependencias
definidas en el proyecto y genera los archivos de
distribución mediante Vite. Render publica posteriormente
el contenido del directorio `dist`.

![Render Frontend Settings](assets/images/sprint-04/render-frontend-settings.jpg)

_Evidencia adicional de despliegue 4. Configuración del repositorio, rama, comando de construcción y directorio de publicación del frontend._

<!-- Pendiente: incorporar evidencia del cluster y la base de datos vitalita en TiDB Cloud. -->

#### 5.2.4.8. Team Collaboration Insights during Sprint

La tabla resume los commits por autor en los cuatro repositorios durante TB2, desde el 14/11/2026 (día siguiente a la entrega de AV2) hasta el 02/12/2026, contados en todas las ramas publicadas en GitHub antes de este pull request. Los autores Git se consolidaron por integrante: `UPC-Skylar` y `Jack Tello` corresponden a Jack Roque; `Alice-keys` y `Alicia Navarro Chang`, a Alicia Navarro; `u20241d945`, a Gabriel Yanac; y `JorgeVidVen`, a Jorge Videla. Entre paréntesis se indica cuántos de esos commits son merges de pull requests.

| Integrante     | Autores Git                          | Vitalita-Report | vitalita-frontend | vitalita-backend | langing-page |   Total |
| -------------- | ------------------------------------ | --------------: | ----------------: | ---------------: | -----------: | ------: |
| Alicia Navarro | `Alice-keys`, `Alicia Navarro Chang` |          34 (6) |            33 (8) |           18 (4) |       11 (3) |  **96** |
| Jack Roque     | `UPC-Skylar`, `Jack Tello`           |               0 |            23 (4) |           14 (8) |            0 |  **37** |
| Gabriel Yanac  | `u20241d945`                         |           7 (1) |                 0 |                0 |            0 |   **7** |
| Paul Espinoza  | `Paul Espinoza`                      |               4 |                 0 |                0 |            0 |   **4** |
| Jorge Videla   | `JorgeVidVen`                        |               2 |                 0 |                0 |            0 |   **2** |
| **Total**      |                                      |          **47** |            **56** |           **32** |       **11** | **146** |

| Actividad              | Evidencia                                                                                                                            | Insight de colaboración                                                                                                                                                                                                                                  |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Integración frontend   | Ramas `feature/backend-api-integration`, `feature/iam-sign-up-api`, `feature/profiles-monitoring-api` y `feature/subscriptions-api`. | Alicia Navarro conectó la Web Application con Vitalita API por bounded context, con pruebas en cada rama.                                                                                                                                                |
| Backend                | Ramas `feature/subscriptions`, `feature/scalar-api-docs` y `feature/remaining-bounded-contexts`.                                     | Alicia Navarro implementó Subscriptions y Scalar; Jack Roque completó Monitoring, Planning y Asset Management.                                                                                                                                           |
| Revisión e integración | Merges de pull requests hacia `develop` y de `develop` hacia `main` en los cuatro repositorios.                                      | Cada cambio se integró por pull request; Jack Roque integró las ramas del backend y del frontend del cierre del Sprint.                                                                                                                                  |
| Informe                | Ramas `docs/*` integradas en `develop` del repositorio Vitalita-Report.                                                              | El informe se trabajó con GitFlow; Gabriel Yanac completó la evaluación heurística y el análisis de entrevistas, Paul Espinoza incorporó las capturas de los tableros de Trello y Jorge Videla, la evidencia de colaboración y del video About-the-Team. |

---

## 5.3. Validation Interviews

La validación de esta entrega se separa de las entrevistas exploratorias del Capítulo II. Su finalidad es evaluar la comprensión, facilidad de uso y utilidad percibida del Landing Page y de la Web Application.

### 5.3.1. Diseño de Entrevistas

**Objetivo general:** evaluar la experiencia de usuarios representantes de cuidadoras y familiares, observando tareas reales sobre la versión funcional de Vitalita.

**Objetivos específicos:**

1. Verificar si el Landing Page comunica claramente el problema y la propuesta de valor.
2. Evaluar el inicio de sesión y la comprensión del acceso por roles.
3. Observar el registro de reportes, signos vitales, medicamentos y actividades.
4. Evaluar la consulta del historial, calendario y resumen de emergencia.
5. Comprobar si el familiar comprende el acceso de solo lectura.
6. Identificar errores de navegación, terminología o retroalimentación visual.

**Participantes objetivo:**

- Enfermeras o cuidadoras de adultos mayores.
- Familiares que participan en el seguimiento de un adulto mayor.

---

#### Segmento 1: Enfermeras o cuidadoras de adultos mayores

**Objetivo de la entrevista:** conocer la experiencia de las cuidadoras al utilizar Vitalita para registrar, organizar y realizar el seguimiento de la información de los adultos mayores.

**Preguntas de la entrevista:**

1. ¿Cuánto tiempo lleva trabajando en el cuidado de adultos mayores y cuáles son sus principales responsabilidades?
2. ¿Cómo organiza actualmente la información de los adultos mayores que tiene a su cargo?
3. ¿Qué dificultades encuentra al registrar y consultar información sobre sus pacientes?
4. ¿Cómo realiza actualmente el seguimiento de los medicamentos y signos vitales de los adultos mayores?
5. ¿Qué información considera importante registrar diariamente sobre el estado del paciente?
6. ¿Cómo organiza las citas médicas, exámenes y actividades pendientes de sus pacientes?
7. ¿Qué dificultades experimenta al buscar registros o información de días anteriores?
8. ¿Cómo comunica actualmente las novedades y observaciones del paciente a sus familiares?
9. Después de explorar Vitalita, ¿considera que la plataforma facilita el registro y seguimiento de la información del adulto mayor?
10. ¿Le resultó sencillo registrar un reporte diario, signos vitales y medicamentos? ¿Qué dificultades encontró?
11. ¿Qué tan fácil le resultó consultar el historial y acceder al resumen de emergencia?
12. ¿Qué mejoras recomendaría para que Vitalita sea más práctica durante su jornada laboral?

**Tareas para cuidadoras:**

- Iniciar sesión en la plataforma.
- Seleccionar un adulto mayor.
- Revisar el resumen de salud.
- Registrar un reporte diario.
- Añadir signos vitales.
- Registrar una dosis de medicamento.
- Revisar el historial.
- Abrir el resumen de emergencia.

---

#### Segmento 2: Familiares de adultos mayores

**Objetivo de la entrevista:** conocer las necesidades de los familiares para mantenerse informados sobre el estado de salud y cuidado de sus adultos mayores, evaluando la facilidad de consulta de la información mediante Vitalita.

**Preguntas de la entrevista:**

1. ¿Cuál es su relación con el adulto mayor y cómo participa actualmente en su cuidado?
2. ¿Cómo recibe actualmente información sobre el estado de salud y las actividades diarias de su familiar?
3. ¿Qué dificultades encuentra al mantenerse informado sobre el cuidado de su familiar cuando no está presente?
4. ¿Cómo organiza actualmente la información sobre medicamentos, citas médicas y antecedentes de su familiar?
5. ¿Qué información le gustaría consultar rápidamente sobre el estado de su familiar?
6. ¿Qué tan importante considera poder consultar un historial de las actividades, observaciones y atenciones del adulto mayor?
7. ¿Considera útil recibir notificaciones cuando la cuidadora registre información importante sobre su familiar? ¿Por qué?
8. ¿Qué información considera indispensable tener disponible ante una emergencia médica?
9. Después de explorar Vitalita, ¿le resultó sencillo ingresar mediante una invitación y consultar la información de su familiar?
10. ¿Le resultó fácil consultar el historial, las citas y los recordatorios? ¿Qué dificultades encontró?
11. ¿Comprendió que su acceso a la plataforma es únicamente de consulta y que no puede modificar los registros realizados por la cuidadora?
12. ¿Qué mejoras recomendaría para que Vitalita facilite el seguimiento de su familiar?

**Tareas para familiares:**

- Ingresar mediante invitación.
- Consultar el estado del adulto mayor.
- Revisar el historial filtrado.
- Consultar citas y recordatorios.
- Revisar notificaciones.
- Abrir el resumen de emergencia sin modificar registros.

---

#### Preguntas posteriores a las tareas

Estas preguntas se realizarán a ambos segmentos después de completar las actividades asignadas:

1. ¿Qué parte de la pantalla le indicó qué debía hacer?
2. ¿Qué información le resultó más útil?
3. ¿Encontró algún término o botón confuso?
4. ¿Qué esperaba que ocurriera después de completar la tarea?
5. ¿Qué cambiaría para utilizar la plataforma durante una jornada real?

---

**Protocolo:** entrevista semiestructurada de 20–30 minutos, modalidad remota o presencial, con consentimiento para registrar observaciones. No se deben almacenar nombres, datos clínicos reales ni información personal innecesaria.

### 5.3.2. Registro de Entrevistas

### Entrevista N.º1

| Campo                 | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**        | ![InterviewValidation1](assets/images/interviews/InterviewValidation1.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Inicia**            | 08:50                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Duración**          | 13:42                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Nombre completo**   | Alvaro Salazar                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Edad**              | 27 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **Distrito**          | Pueblo Libre                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Segmento objetivo** | Enfermera o cuidadora                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Resumen**           | El entrevistado cuenta con aproximadamente cinco años de experiencia en el cuidado de adultos mayores. Actualmente organiza la información de sus pacientes mediante cuadernos y WhatsApp, lo que provoca que los registros estén dispersos. Considera que Vitalita es una herramienta útil para centralizar la información, registrar reportes diarios, gestionar citas médicas y consultar historiales. Como principales mejoras, recomienda hacer más visibles algunos botones, simplificar la navegación y mejorar los mensajes de confirmación. |
| **URL**               | [Ver entrevista N.º1](https://youtu.be/kEA6nsTNg8k)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

### Entrevista N.º2

| Campo                 | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Screenshot**        | ![Entrevista N.º2](assets/images/interviews/InterviewValidation2.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Inicia**            | 10:04                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Duración**          | 18:40                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Nombre completo**   | Jennifer Riveros                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Edad**              | 26 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Distrito**          | Chorrillos                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Segmento objetivo** | Enfermera o cuidadora                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Resumen**           | La entrevistada cuenta con ocho años de experiencia trabajando con adultos mayores y realiza actividades como el control de signos vitales y la administración de medicamentos. Actualmente utiliza hojas de control y alarmas en su celular, lo que dificulta consultar registros anteriores. Considera que Vitalita facilitaría el seguimiento de los pacientes y la organización de medicamentos. Recomienda incorporar indicaciones en los formularios, diferenciar visualmente los medicamentos pendientes y administrados, y mejorar los accesos rápidos desde dispositivos móviles. |
| **URL**               | [Ver entrevista N.º2](https://www.youtube.com/watch?v=q-U1TOLrZms)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

### Entrevista N.º3

| Campo                 | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**        | ![Entrevista N.º3](assets/images/interviews/InterviewValidation3.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Inicia**            | 13:47                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Duración**          | 22:12                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Nombre completo**   | Winnie Merino                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Edad**              | 27 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Distrito**          | Breña                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Segmento objetivo** | Enfermera o cuidadora                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Resumen**           | La entrevistada tiene nueve años de experiencia como cuidadora domiciliaria y actualmente atiende a dos adultos mayores en diferentes horarios. Utiliza cuadernos y su celular para organizar la información, pero encuentra dificultades para mantener separados los registros y recordar las actividades pendientes. Valora positivamente la gestión de múltiples pacientes y los reportes diarios de Vitalita. Recomienda incorporar opciones rápidas para registrar observaciones frecuentes, organizar las actividades por horarios y mejorar la visualización de pacientes y tareas pendientes. |
| **URL**               | [Ver entrevista N.º3](https://www.youtube.com/watch?v=vI2cMLiW3LA)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

### Entrevista N.º4

| Campo                 | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**        | ![Entrevista N.º4](assets/images/interviews/InterviewValidation4.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Inicia**            | 09:00                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Duración**          | 17:23                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Nombre completo**   | Kiara Poma                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Edad**              | 24 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Distrito**          | Chorrillos                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Segmento objetivo** | Familiar de adulto mayor                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Resumen**           | La entrevistada tiene un padre de 78 años que cuenta con el apoyo de una cuidadora durante el día. Actualmente recibe información mediante WhatsApp y llamadas, pero no siempre puede revisar los mensajes debido a sus responsabilidades laborales. Considera que Vitalita facilitaría el seguimiento del estado de salud de su padre mediante el panel familiar, el historial y las notificaciones. Recomienda utilizar explicaciones sencillas para los datos médicos, destacar las novedades recientes y facilitar el acceso al resumen de emergencia desde el celular. |
| **URL**               | [Ver entrevista N.º4](https://www.youtube.com/watch?v=NNcSk5A3WqI)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

### Entrevista N.º5

| Campo                 | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**        | ![Entrevista N.º5](assets/images/interviews/InterviewValidation5.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Inicia**            | 07:23                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Duración**          | 13:36                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Nombre completo**   | Luis Cisneros                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Edad**              | 27 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Distrito**          | La Molina                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Segmento objetivo** | Familiar de adulto mayor                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Resumen**           | El entrevistado tiene una madre de 81 años y comparte las responsabilidades de su cuidado con sus hermanos. Identifica dificultades para compartir información familiar, debido a que las indicaciones médicas y novedades suelen quedar dispersas en diferentes conversaciones de WhatsApp. Valora la centralización de información y el acceso mediante invitaciones para familiares autorizados. Recomienda mejorar los filtros del historial, diferenciar los registros por categorías y mostrar claramente la fecha y hora de la última actualización. |
| **URL**               | [Ver entrevista N.º5](https://youtu.be/rXvJUCXHsxk)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

### Entrevista N.º6

| Campo                 | Información                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Screenshot**        | ![Entrevista N.º6](assets/images/interviews/InterviewValidation6.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Inicia**            | 08:50                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Duración**          | 17:15                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Nombre completo**   | Matthew Okuhama                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Edad**              | 22 años                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Distrito**          | Jesus Maria                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Segmento objetivo** | Familiar de adulto mayor                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Resumen**           | El entrevistado tiene 23 años y participa en el cuidado de su abuela de 79 años, aunque sus estudios y trabajo limitan el tiempo que puede dedicarle. Actualmente utiliza WhatsApp para mantenerse informado junto con su familia, pero considera complicado encontrar información específica entre tantos mensajes. Destaca la utilidad del panel familiar, el historial, las citas médicas y las notificaciones de Vitalita. Recomienda agregar una sección de novedades recientes, mejorar los accesos directos y permitir personalizar las notificaciones para facilitar el seguimiento desde el celular. |
| **URL**               | [Ver entrevista N.º6](https://www.youtube.com/watch?v=Hlw0I6FHhkU)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

### 5.3.3. Evaluaciones según heurísticas

Con el objetivo de identificar problemas de usabilidad y
oportunidades de mejora en Vitalita, se realizó una evaluación
heurística basada en los diez principios de usabilidad
propuestos por Jakob Nielsen.

La evaluación comprende el Landing Page y la Web Application,
considerando aspectos de navegación, consistencia visual,
accesibilidad, comprensión de la información, prevención de
errores y facilidad de interacción.

Para clasificar los problemas identificados se emplea la
siguiente escala de severidad:

| Severidad | Clasificación | Descripción                                                    |
| --------- | ------------- | -------------------------------------------------------------- |
| 1         | Cosmético     | Problema de presentación que no impide completar una tarea.    |
| 2         | Menor         | Problema que genera dificultades leves durante la interacción. |
| 3         | Mayor         | Problema que dificulta considerablemente una tarea importante. |
| 4         | Crítico       | Problema grave que requiere una corrección prioritaria.        |

#### Datos de la evaluación

| Campo                    | Detalle                                                                                                                                                                                                             |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Carrera**              | Ingeniería de Software                                                                                                                                                                                              |
| **Curso**                | Aplicaciones Web                                                                                                                                                                                                    |
| **Sección**              | 8074                                                                                                                                                                                                                |
| **Profesores**           | Docente del curso                                                                                                                                                                                                   |
| **Auditor**              | Mobvite (Gabriel Yanac)                                                                                                                                                                                             |
| **Clientes**             | Participantes de la validación ([5.3.2](#532-registro-de-entrevistas)): Alvaro Salazar, Jennifer Riveros y Winnie Merino (cuidadoras) y Kiara Poma, Luis Cisneros y Matthew Okuhama (familiares de adultos mayores) |
| **Site o App a evaluar** | Landing Page: [https://mobvite.github.io/langing-page/](https://mobvite.github.io/langing-page/)<br>Web Application: [https://vitalita-frontend.onrender.com](https://vitalita-frontend.onrender.com)               |

**Tareas a evaluar**

1. Landing Page: navegación entre secciones, cambio de idioma, carrusel de planes, botones de registro e inicio de sesión, preguntas frecuentes, navegación con teclado y enlaces del footer, en escritorio y en vista móvil.
2. Web Application, con cuentas de prueba de cuidadora y de familiar: autenticación, gestión de adultos mayores, resumen de salud, reportes diarios, historial, acceso familiar, resumen de emergencia, suscripciones y actualización de perfiles.
3. Validación de campos obligatorios, registro de información, cancelación de formularios, filtrado de registros, cambio de idioma y navegación con teclado.

**Tareas no incluidas en esta versión de la evaluación**

1. Funciones del rol administrador.
2. Pagos con tarjetas reales: Culqi opera en modo prueba.
3. Uso directo de Vitalita API, documentada en la sección 5.2.4.6.

#### Evaluación heurística del Landing Page

Se evaluó la versión desplegada del Landing Page de Vitalita,
considerando su presentación en escritorio y una vista móvil.

Durante la evaluación se revisó la navegación entre secciones,
el selector de idioma, el carrusel de planes, los botones de
registro e inicio de sesión, las preguntas frecuentes, la
navegación mediante teclado y los enlaces del footer.

Las pruebas realizadas permitieron comprobar el funcionamiento
de estos elementos en los escenarios evaluados.

#### Resultados de la evaluación

| ID  | Heurística                                            | Resultado                                                                                                             |
| --- | ----------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| H01 | Visibilidad del estado del sistema                    | La navegación identifica la sección activa y el selector de idioma indica la opción seleccionada.                     |
| H02 | Correspondencia con el mundo real                     | Se identificó una oportunidad de mejora en la descripción del monitoreo en tiempo real.                               |
| H03 | Control y libertad del usuario                        | El usuario puede desplazarse entre las diferentes secciones mediante el menú de navegación.                           |
| H04 | Consistencia y estándares                             | Se identificó una inconsistencia en la denominación del plan gratuito.                                                |
| H05 | Prevención de errores                                 | Los botones redirigen correctamente a la aplicación. La evaluación de formularios se realizará en la Web Application. |
| H06 | Reconocimiento antes que recuerdo                     | Se identificó una oportunidad de mejora en la presentación de la acción dirigida a familiares.                        |
| H07 | Flexibilidad y eficiencia de uso                      | Se verificó la navegación mediante teclado y el funcionamiento del selector de idioma.                                |
| H08 | Diseño estético y minimalista                         | Se identificó una oportunidad de mejora en la distribución del espacio del Hero.                                      |
| H09 | Reconocimiento, diagnóstico y recuperación de errores | El Landing Page no incluye formularios con validación; esta heurística se evalúa en la Web Application (ver HE-09).   |
| H10 | Ayuda y documentación                                 | Se dispone de preguntas frecuentes, información legal y canales de contacto visibles.                                 |

#### HE-01. Diferencia de jerarquía entre segmentos objetivo

- **Heurística:** H06. Reconocimiento antes que recuerdo.
- **Severidad:** 2 - Menor.
- **Ubicación:** Hero principal del Landing Page.
- **Problema:** La opción dirigida a cuidadores se presenta
  como un botón sólido, mientras que la opción dirigida a
  familiares aparece únicamente como texto. Esta diferencia
  puede dificultar el reconocimiento de la segunda opción
  como elemento interactivo.
- **Recomendación:** Incorporar un estilo de botón secundario
  con borde visible para la opción dirigida a familiares.

![HE-01](assets/images/new_landing/hero_principal.png)

_Evidencia HE-01. Presentación de las acciones principales._

#### HE-02. Interpretación ambigua del monitoreo en tiempo real

- **Heurística:** H02. Correspondencia entre el sistema y el mundo real.
- **Severidad:** 2 - Menor.
- **Ubicación:** Sección For Families and Emergencies.
- **Problema:** La expresión Real-Time Monitoring y la imagen
  de monitoreo 24/7 podrían generar expectativas de un
  seguimiento automatizado y continuo del estado del adulto
  mayor, cuando la plataforma permite consultar los registros
  introducidos en el sistema.
- **Recomendación:** Emplear una descripción más precisa del
  seguimiento e incorporar una captura representativa del
  dashboard familiar.

![HE-02](assets/images/new_landing/for_families.png)

_Evidencia HE-02. Descripción del seguimiento familiar._

#### HE-03. Inconsistencia en la nomenclatura de los planes

- **Heurística:** H04. Consistencia y estándares.
- **Severidad:** 1 - Cosmético.
- **Ubicación:** Secciones Plans y FAQ.
- **Problema:** El plan gratuito se denomina Freemium en la
  sección de planes y Free Plan en las preguntas frecuentes,
  lo que puede generar confusión.
- **Recomendación:** Unificar la denominación del plan gratuito
  en todas las secciones del producto.

![HE-03A](assets/images/new_landing/for_families.png)

_Evidencia HE-03A. Denominación Freemium en la sección de planes._

![HE-03B](assets/images/new_landing/faq.png)

_Evidencia HE-03B. Denominación Free Plan en las preguntas frecuentes._

#### HE-04. Aprovechamiento del espacio en pantallas amplias

- **Heurística:** H08. Diseño estético y minimalista.
- **Severidad:** 1 - Cosmético.
- **Ubicación:** Hero principal del Landing Page.
- **Problema:** En resoluciones amplias existe una separación
  considerable entre el contenido textual y el elemento
  gráfico, generando un espacio central poco aprovechado.
- **Recomendación:** Establecer un ancho máximo para el
  contenedor principal y ajustar la distribución de columnas
  para mejorar el equilibrio visual.

![HE-04](assets/images/new_landing/hero_principal.png)

_Evidencia HE-04. Distribución del contenido en escritorio._

#### Conclusiones de la evaluación del Landing Page

La evaluación permitió identificar cuatro oportunidades de
mejora, correspondientes a dos problemas cosméticos y dos
problemas de severidad menor.

En los escenarios revisados no se identificaron problemas
de severidad mayor o crítica. Los elementos de navegación,
internacionalización y acceso a las funcionalidades principales
respondieron correctamente durante las pruebas realizadas.

Las recomendaciones se orientan principalmente a mejorar
la consistencia de la información, la identificación de las
acciones interactivas y el equilibrio visual del contenido.

La evaluación se complementará con la revisión de los flujos
funcionales de la Web Application.

#### Evaluación heurística de la Web Application

Se realizó la evaluación heurística de la versión desplegada de
Vitalita utilizando cuentas de prueba correspondientes a los
roles de cuidador y familiar de adulto mayor.

Durante la evaluación se revisaron los módulos de autenticación,
gestión de adultos mayores, resumen de salud, reportes diarios,
historial, acceso familiar, resumen de emergencia, suscripciones
y actualización de perfiles.

Asimismo, se realizaron pruebas de validación de campos
obligatorios, registro de información, cancelación de formularios,
filtrado de registros, cambio de idioma y navegación mediante
teclado.

##### Resultados de la evaluación

| ID  | Heurística                                            | Resultado                                                                                                                                                                              |
| --- | ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| H01 | Visibilidad del estado del sistema                    | Se presentan notificaciones de éxito y estados de suscripción. Sin embargo, se identificó una oportunidad de mejora en la comunicación de la antigüedad de los registros clínicos.     |
| H02 | Correspondencia entre el sistema y el mundo real      | La terminología utilizada resulta comprensible en general, aunque algunos datos clínicos faltantes se representan mediante símbolos ambiguos.                                          |
| H03 | Control y libertad del usuario                        | Se verificó la cancelación de formularios y el retorno entre pantallas. No se identificó una opción visible de recuperación de contraseña.                                             |
| H04 | Consistencia y estándares                             | La aplicación mantiene una identidad visual uniforme. Se identificó una inconsistencia en la presentación del perfil del cuidador desde la cuenta familiar.                            |
| H05 | Prevención de errores                                 | Los formularios identifican campos obligatorios y presentan validaciones. La confirmación de operaciones destructivas y los límites de valores clínicos requieren pruebas adicionales. |
| H06 | Reconocimiento antes que recuerdo                     | La navegación lateral utiliza iconos acompañados de texto. Algunas acciones secundarias se representan únicamente mediante iconos.                                                     |
| H07 | Flexibilidad y eficiencia de uso                      | Se verificó el funcionamiento de los filtros del historial, el selector de idioma y la navegación mediante teclado.                                                                    |
| H08 | Diseño estético y minimalista                         | La información se organiza mediante tarjetas, formularios y tablas con una jerarquía visual clara.                                                                                     |
| H09 | Reconocimiento, diagnóstico y recuperación de errores | El inicio de sesión presenta mensajes específicos de validación. En la actualización del perfil se identificó un mensaje de error genérico.                                            |
| H10 | Ayuda y documentación                                 | Se presentan instrucciones en formularios, explicaciones sobre permisos de acceso y textos informativos en el resumen de emergencia.                                                   |

#### HE-05. Información antigua presentada como estado actual

- **Heurística:** H01. Visibilidad del estado del sistema.
- **Severidad:** 3 - Mayor.
- **Ubicación:** Dashboard del cuidador y del familiar.
- **Problema:** El dashboard presenta el estado del adulto
  mayor como información correspondiente al día actual.
  Sin embargo, los registros mostrados corresponden al
  26 de noviembre de 2026, mientras que la fecha indicada
  en el dashboard del cuidador es el 2 de diciembre de 2026.
  Aunque se muestra la fecha de actualización del reporte,
  no existe una advertencia destacada sobre la antigüedad
  de la información. Esto podría ocasionar que el usuario
  interprete registros anteriores como indicadores actuales
  del estado del adulto mayor.
- **Recomendación:** Incorporar indicadores de antigüedad
  de los registros, mostrar la fecha y hora completa de
  cada medición y presentar una advertencia cuando los
  datos no correspondan al día actual. Diferenciar el
  último estado registrado del estado actual del paciente.

![HE-05A](assets/images/heuristic-evaluation/web-aplication/caregiver/caregiver_dashboard.png)

_Evidencia HE-05A. Resumen de salud del cuidador con registros anteriores._

![HE-05B](assets/images/heuristic-evaluation/web-aplication/family/family_dashboard.png)

_Evidencia HE-05B. Dashboard familiar con fecha de actualización anterior._

#### HE-06. Representación ambigua de datos clínicos faltantes

- **Heurística:** H02. Correspondencia entre el sistema y el mundo real.
- **Severidad:** 2 - Menor.
- **Ubicación:** Dashboard y resumen de emergencia.
- **Problema:** Los valores de signos vitales que no cuentan
  con información registrada se representan mediante guiones.
  Esta representación no permite identificar claramente si
  el dato no ha sido registrado, no está disponible o existe
  algún problema durante su recuperación.
- **Recomendación:** Sustituir los guiones por mensajes
  descriptivos como "Sin medición registrada" o
  "Información no disponible". En el perfil del cuidador,
  proporcionar un acceso directo al registro correspondiente
  cuando sea aplicable.

![HE-06](assets/images/heuristic-evaluation/web-aplication/family/family_dashboard.png)

_Evidencia HE-06. Saturación de oxígeno sin información registrada._

#### HE-07. Ausencia de etiquetas visibles en acciones secundarias

- **Heurística:** H06. Reconocimiento antes que recuerdo.
- **Severidad:** 2 - Menor.
- **Ubicación:** Dashboard del cuidador, sección Today's medication.
- **Problema:** Las acciones ubicadas en la tarjeta de
  medicamentos se representan mediante iconos de lista
  y adición sin etiquetas textuales visibles. Los usuarios
  con menor experiencia tecnológica podrían tener
  dificultades para identificar la finalidad de cada acción.
- **Recomendación:** Incorporar etiquetas visibles como
  "Ver medicamentos" y "Registrar medicamento", o
  complementar los iconos con textos de ayuda accesibles
  mediante el foco del teclado y el puntero.

![HE-07](assets/images/heuristic-evaluation/web-aplication/caregiver/caregiver_dashboard.png)

_Evidencia HE-07. Acciones secundarias del módulo de medicamentos._

#### HE-08. Confusión entre el perfil del cuidador y los datos del familiar

- **Heurística:** H04. Consistencia y estándares.
- **Severidad:** 2 - Menor.
- **Ubicación:** Sección Caregiver profile de la cuenta familiar.
- **Problema:** Al acceder desde el rol de familiar, la opción
  Caregiver profile presenta una tarjeta con información
  del profesional responsable del cuidado. En la misma
  pantalla aparece un formulario denominado My data que
  permite actualizar información personal. La combinación
  de ambos elementos bajo el encabezado Professional profile
  dificulta reconocer a qué usuario pertenecen los datos
  editables.
- **Recomendación:** Separar la consulta de información del
  cuidador de la edición de los datos personales del familiar.
  Incorporar una sección My profile para el familiar y
  mantener Caregiver profile como una vista claramente
  identificada de consulta.

![HE-08](assets/images/heuristic-evaluation/web-aplication/family/success_data_updated.png)

_Evidencia HE-08. Información del cuidador y formulario de datos personales en una misma pantalla._

#### HE-09. Mensaje de validación poco específico

- **Heurística:** H09. Reconocimiento, diagnóstico y recuperación de errores.
- **Severidad:** 2 - Menor.
- **Ubicación:** Formulario de actualización de datos personales.
- **Problema:** Al intentar actualizar el perfil sin completar
  uno de los campos obligatorios, la aplicación presenta
  el mensaje general "Complete the required fields".
  Sin embargo, no resalta visualmente el campo que necesita
  ser corregido ni incorpora un mensaje específico junto
  a este, a diferencia de las validaciones del inicio
  de sesión.
- **Recomendación:** Identificar individualmente los campos
  inválidos mediante bordes, mensajes descriptivos y un
  desplazamiento del foco hacia el primer campo que
  requiere corrección.

![HE-09A](assets/images/heuristic-evaluation/web-aplication/family/caregiver_profile.png)

_Evidencia HE-09A. Mensaje general de validación en el perfil._

![HE-09B](assets/images/heuristic-evaluation/web-aplication/login_error.png)

_Evidencia HE-09B. Validación específica de campos en el inicio de sesión, utilizada como referencia de mejora._

#### HE-10. Ausencia de una opción visible de recuperación de contraseña

- **Heurística:** H03. Control y libertad del usuario.
- **Severidad:** 2 - Menor.
- **Ubicación:** Pantalla de inicio de sesión.
- **Problema:** En la pantalla de autenticación se presentan
  los campos de correo electrónico y contraseña, además
  de una opción para crear una cuenta de cuidador.
  No obstante, no se identifica un enlace visible para
  recuperar la contraseña en caso de olvido.
- **Recomendación:** Incorporar una opción de recuperación
  de contraseña que permita iniciar un procedimiento
  seguro de restablecimiento mediante el correo electrónico
  registrado por el usuario.

![HE-10](assets/images/heuristic-evaluation/web-aplication/main_screen_login.png)

_Evidencia HE-10. Pantalla de autenticación sin opción visible de recuperación de contraseña._

#### Evidencias de cumplimiento de heurísticas

Además de los problemas identificados, se encontraron
elementos que contribuyen positivamente a la usabilidad
de la Web Application.

**Validación de campos obligatorios**

La aplicación identifica los campos obligatorios y presenta
mensajes de validación al introducir información incorrecta
o incompleta.

![Validación de campos](assets/images/heuristic-evaluation/web-aplication/register_validation.png)

_Evidencia de validación de campos en el inicio de sesión._

**Control y libertad del usuario**

Los formularios cuentan con acciones de guardado y cancelación,
permitiendo que el usuario abandone una operación antes
de completarla.

![Formulario de adulto mayor](assets/images/heuristic-evaluation/web-aplication/caregiver/older_adults_form.png)

_Evidencia de identificación de campos obligatorios y opción de cancelación._

**Visibilidad del estado del sistema**

La aplicación presenta notificaciones de confirmación
cuando los datos personales se actualizan correctamente.
Asimismo, el módulo de suscripciones permite identificar
el plan activo, su vigencia y los estados de las
operaciones de pago registradas.

![Confirmación de actualización](assets/images/heuristic-evaluation/web-aplication/family/success_data_updated.png)

_Evidencia de notificación de éxito al actualizar información._

![Estado de suscripción](assets/images/heuristic-evaluation/web-aplication/caregiver/subscriptions.png)

_Evidencia de visualización de estados de suscripción y pagos._

**Flexibilidad y eficiencia de uso**

El historial del adulto mayor dispone de filtros por
palabras clave, rangos de fechas y tipos de registros.
También permite restablecer los filtros seleccionados.

![Filtros del historial](assets/images/heuristic-evaluation/web-aplication/family/family_history.png)

_Evidencia de las opciones de filtrado del historial._

**Ayuda y documentación**

El formulario de invitación familiar explica que los
familiares tendrán acceso de solo lectura al seguimiento
del adulto mayor. Esta información permite comprender
el alcance de la autorización antes de realizar la acción.

![Invitación familiar](assets/images/heuristic-evaluation/web-aplication/caregiver/family_invitation.png)

_Evidencia de información contextual durante la creación de invitaciones._

#### Conclusiones de la evaluación de la Web Application

La evaluación heurística de la Web Application permitió
identificar seis oportunidades de mejora, correspondientes
a cinco problemas de severidad menor y un problema de
severidad mayor.

Los principales hallazgos se relacionan con la comunicación
de la antigüedad de la información clínica, la representación
de datos faltantes, la identificación de acciones y la
claridad de los formularios.

Las pruebas realizadas también evidenciaron aspectos
favorables en la validación de campos, la navegación,
la cancelación de operaciones, la confirmación de
actualizaciones y el filtrado de información.

Se recomienda priorizar la mejora de los indicadores
de actualización de registros clínicos, debido a la
importancia de distinguir información histórica de
información correspondiente al día actual.

#### Resumen general de la evaluación heurística

| Severidad     | Landing Page | Web Application |  Total |
| ------------- | -----------: | --------------: | -----: |
| 1 - Cosmético |            2 |               0 |      2 |
| 2 - Menor     |            2 |               5 |      7 |
| 3 - Mayor     |            0 |               1 |      1 |
| 4 - Crítico   |            0 |               0 |      0 |
| **Total**     |        **4** |           **6** | **10** |

La evaluación conjunta del Landing Page y la Web Application
permitió identificar diez oportunidades de mejora orientadas
a incrementar la claridad, consistencia y facilidad de
uso de Vitalita.

En los escenarios evaluados no se identificaron problemas
de severidad crítica. Sin embargo, esto no implica la
ausencia de problemas en funcionalidades o escenarios
que no formaron parte de la evaluación.

La evaluación se realizó mediante inspección de las
interfaces y pruebas de interacción con cuentas de prueba.
Las severidades corresponden al criterio del evaluador.
No se realizaron pagos reales ni una auditoría exhaustiva
de seguridad, accesibilidad o validación clínica.

Los hallazgos constituyen una referencia para la mejora
continua del producto, considerando especialmente las
necesidades de cuidadores y familiares con diferentes
niveles de familiaridad con la tecnología.

## 5.4. Video About-the-Product

El video **About-the-Product** presenta la versión final de Vitalita en 2:53 minutos. Inicia con el problema de la información dispersa en el cuidado de adultos mayores y expone la propuesta de valor de Vitalita, junto con el Landing Page: un registro único del cuidado diario compartido entre la cuidadora y la familia. Luego muestra el recorrido de la cuidadora en la Web Application y el recorrido del familiar que accede por invitación al seguimiento. A continuación presenta los testimonios de Winnie Merino, cuidadora, y Matthew Okuhama, familiar, ambos participantes de las entrevistas de validación descritas en el [apartado 5.3.2](#532-registro-de-entrevistas). Finalmente, presenta los planes de suscripción y termina con un cierre que resume la propuesta.

| Inicio aproximado | Sección                   |
| ----------------- | ------------------------- |
| `00:00`           | Problema                  |
| `00:13`           | Propuesta de valor        |
| `00:24`           | Recorrido de la cuidadora |
| `01:07`           | Recorrido del familiar    |
| `01:23`           | Testimonios               |
| `02:30`           | Planes                    |
| `02:45`           | Cierre                    |

![Captura del Video About-the-Product](assets/images/others/about-the-product-tb2.jpg)

_Figura 101. Captura del Video About-the-Product: testimonio de Winnie Merino, cuidadora participante de las entrevistas de validación._

| Campo         | Estado                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Plataforma    | YouTube                                                                                                                                                                                                                                                                                                                                                                                       |
| URL           | [Video About the product](https://youtu.be/d3d6P8uDLns)                                                                                                                                                                                                                                                                                                                                       |
| Plataforma    | Clipcharm                                                                                                                                                                                                                                                                                                                                                                                     |
| URL           | [Video About the product](https://upcedupe-my.sharepoint.com/personal/u20231d637_upc_edu_pe/_layouts/15/stream.aspx?id=%2Fpersonal%2Fu20231d637%5Fupc%5Fedu%5Fpe%2FDocuments%2Fupc%2Dpre%2D202620%2D1asi0730%2D8074%2Dmobvite%2Dabout%2Dthe%2Dproduct%2Dsprint%2D3%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2Ec3effbcb%2D681a%2D41fa%2Dbce0%2D85bf7789d3b6) |
| Duración      | 2:53 min                                                                                                                                                                                                                                                                                                                                                                                      |
| Participantes | Equipo Vitalita                                                                                                                                                                                                                                                                                                                                                                               |

# Conclusiones

## Conclusiones y recomendaciones

En esta sección se contrastan los Problem Statements, Assumptions y Hypothesis Statements definidos en el proceso de Lean UX (sección 1.2.2) con los resultados obtenidos en las entrevistas de validación (sección 5.3.2), realizadas con tres enfermeras o cuidadoras y tres familiares de adultos mayores que interactuaron con el Landing Page y la Web Application. A partir de ello se plantean recomendaciones para el Roadmap de los productos digitales de Vitalita.

### Conclusiones

**1. Sobre el Problem Statement.** Las entrevistas confirmaron el problema planteado: los seis participantes organizan hoy la información del cuidado con medios dispersos, como cuadernos, hojas de control, alarmas del celular y conversaciones de WhatsApp, y reconocieron que esto dificulta consultar registros anteriores y mantener informada a la familia. La propuesta de centralizar el seguimiento en un espacio compartido fue valorada positivamente por los dos segmentos. Sin embargo, el criterio de éxito del Problem Statement, que exige observar un uso recurrente de la plataforma, no puede verificarse todavía, porque la validación fue cualitativa y no incluyó un periodo de uso continuo.

**2. Sobre las Assumptions.** El comportamiento observado confirmó las principales suposiciones de usuario: las cuidadoras usan el celular a diario, una cuidadora puede atender a más de un adulto mayor (caso de Winnie Merino, que atiende a dos) y el cuidado de un adulto mayor puede involucrar a varios familiares (caso de Luis Cisneros, que lo comparte con sus hermanos). También se confirmó que Vitalita compite principalmente contra un hábito, el registro en papel, y no contra otra aplicación. Como diferencia frente a lo supuesto, varios participantes pidieron acceder desde el celular con mayor rapidez, lo que muestra que el uso móvil es más importante de lo previsto. Además, los participantes de la validación tuvieron entre 22 y 27 años, mientras que en el needfinding dos de tres cuidadoras superaban los 50 años, por lo que la muestra no representa a todo el segmento.

**3. Sobre los Hypothesis Statements.** La siguiente tabla resume el estado de cada hipótesis frente a su criterio de éxito:

| Hipótesis                     | Criterio de éxito                                                    | Evidencia de la validación                                                                                        | Estado                                                           |
| ----------------------------- | -------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| H1. Registro de citas médicas | 80 % de las citas registradas dentro de las 24 horas                 | Alvaro Salazar y Matthew Okuhama destacaron la gestión de citas médicas                                           | Evidencia cualitativa favorable; criterio cuantitativo no medido |
| H2. Exámenes con evidencia    | 70 % de exámenes con resultado o evidencia, localizables después     | Ningún participante se refirió directamente a esta funcionalidad                                                  | Sin evidencia suficiente                                         |
| H3. Seguimiento diario        | 60 % de cuidadoras registrando cinco de cada siete días              | Alvaro Salazar, Jennifer Riveros y Winnie Merino valoraron los reportes diarios y el seguimiento de pacientes     | Evidencia cualitativa favorable; criterio cuantitativo no medido |
| H4. Recordatorios             | 75 % de recordatorios revisados antes de su fecha                    | Jennifer Riveros usa alarmas y Winnie Merino tiene dificultades para recordar actividades pendientes              | Necesidad confirmada; criterio cuantitativo no medido            |
| H5. Panel para familiares     | 60 % de familiares invitados activos al menos una vez por semana     | Kiara Poma, Luis Cisneros y Matthew Okuhama destacaron el panel familiar, el historial y el acceso por invitación | Evidencia cualitativa favorable; criterio cuantitativo no medido |
| H6. Reporte consolidado       | 80 % de participantes generan el reporte y encuentran la información | Kiara Poma pidió facilitar el acceso al resumen de emergencia desde el celular                                    | Evidencia parcial                                                |
| H7. Suscripción y pagos       | Usuarios completan el flujo de suscripción y se observa conversión   | No se evaluó durante las entrevistas                                                                              | No validada                                                      |

En conjunto, las hipótesis relacionadas con el seguimiento diario, las citas y el panel familiar cuentan con evidencia cualitativa favorable. Ninguna puede darse por validada según sus criterios cuantitativos, porque estos requieren medir el uso real durante un periodo determinado.

**4. Sobre la solución desarrollada.** Al cierre del proyecto, Vitalita cuenta con un Landing Page desplegado en GitHub Pages, con soporte en inglés y español y llamadas a la acción hacia la Web Application para cada segmento; una Web Application desplegada en Render; y un RESTful API propio desarrollado con ASP.NET Core, organizado por bounded contexts siguiendo Domain-Driven Design, con autenticación mediante JWT, persistencia en TiDB Cloud y documentación con OpenAPI. Al cierre del Sprint 4, la Web Application consume Vitalita API en todos sus módulos. El documento OpenAPI publicado ([https://vitalita-api.onrender.com/openapi/v1.json](https://vitalita-api.onrender.com/openapi/v1.json)) registra 21 recursos de negocio, además del health check, en 45 rutas y 83 operaciones, y se consulta con Scalar. El pago de las suscripciones se integra con Culqi como servicio de terceros, en modo prueba.

**5. Sobre el trabajo en equipo.** El uso de GitFlow, Conventional Commits y Pull Requests permitió mantener la trazabilidad entre las User Stories, los commits y las evidencias de cada Sprint. Como aprendizaje, la autoría técnica quedó concentrada en pocos integrantes y el tablero de gestión no siempre se actualizó al ritmo del desarrollo, lo que dificultó reflejar el avance real en algunos Sprints.

### Recomendaciones

Las recomendaciones para el Roadmap de los productos digitales de Vitalita se organizan por horizonte:

| Horizonte     | Recomendación                                                                                                                                                                                                            | Origen                |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------- |
| Corto plazo   | Realizar un piloto de cuatro semanas con cuidadoras y familiares reales para medir los criterios de éxito de H1 a H7 con datos de uso                                                                                    | Conclusión 3          |
| Corto plazo   | Validar con usuarios el flujo completo de suscripción y pago (H7), y el reporte consolidado (H6)                                                                                                                         | Conclusión 3          |
| Corto plazo   | Ampliar la validación a cuidadoras mayores de 50 años, que son parte importante del segmento                                                                                                                             | Conclusión 2          |
| Corto plazo   | Aplicar las mejoras de usabilidad pedidas en la validación: botones más visibles, mensajes de confirmación más claros, indicaciones en los formularios y diferencia visual entre medicamentos pendientes y administrados | Entrevistas 1 y 2     |
| Mediano plazo | Priorizar la experiencia móvil, con accesos rápidos y acceso directo al resumen de emergencia, evaluando una Progressive Web App                                                                                         | Entrevistas 2, 4 y 6  |
| Mediano plazo | Agregar una sección de novedades recientes, filtros y categorías en el historial, la fecha de la última actualización y notificaciones personalizables para los familiares                                               | Entrevistas 4, 5 y 6  |
| Mediano plazo | Incorporar plantillas de observaciones frecuentes y organizar las actividades por horario, para cuidadoras que atienden a varios adultos mayores                                                                         | Entrevista 3          |
| Largo plazo   | Explorar a las agencias de cuidado como canal de adquisición, a través del plan Agencia                                                                                                                                  | Business Assumption 6 |
| Largo plazo   | Revisar con asesoría legal el tratamiento de datos de salud conforme a la Ley N.° 29733, antes de una operación comercial                                                                                                | Marco normativo       |

Para el equipo, se recomienda distribuir la autoría técnica mediante programación en pares y revisiones cruzadas de Pull Requests, y actualizar el tablero de gestión durante el Sprint y no solo al cerrarlo.

## Video About-the-Team

El video **About the team** presenta a los cinco integrantes de Mobvite y resume sus responsabilidades, aportes técnicos y aprendizajes durante el desarrollo de Vitalita. Cada participación relaciona el trabajo individual con el resultado colaborativo: planificación y coordinación, investigación con usuarios, implementación del frontend, integración de servicios, documentación y organización de los artefactos del proyecto.

| Sección                                              | Responsable                   | Contenido principal                                                                               | Inicio     | Fin        |
| ---------------------------------------------------- | ----------------------------- | ------------------------------------------------------------------------------------------------- | ---------- | ---------- |
| Presentación y coordinación del trabajo              | Paul Alexandro Espinoza Lopez | Organización del equipo, distribución de tareas, comunicación y seguimiento de los entregables    | `00:00:00` | `00:03:13` |
| Investigación, experiencia de usuario y Landing Page | Alicia Avril Navarro Chang    | Entrevistas, análisis de usuarios, decisiones de diseño y aportes al Landing Page                 | `00:03:14` | `00:04:51` |
| Implementación e integración de la Web Application   | Jack Eddie Roque Tello        | Desarrollo del frontend con Vue, integración de bounded contexts y servicios externos             | `00:04:52` | `00:05:58` |
| Apoyo en artefactos y consolidación del informe      | Jorge Joseph Videla Ventura   | Participación en la organización de artefactos y documentación del proyecto                       | `00:05:59` | `00:06:05` |
| Arquitectura, documentación y cierre                 | Gabriel Stefano Yanac Flores  | Planificación, diseño, documentación técnica y relación entre autenticación, perfiles y monitoreo | `00:06:06` | `00:07:14` |

![Captura del Video About-the-Team](assets/images/others/about-the-team-tb2.png)

_Figura 102. Captura del Video About-the-Team de Mobvite._

| Campo            | Detalle                                                                                               |
| ---------------- | ----------------------------------------------------------------------------------------------------- |
| Título           | About the team                                                                                        |
| Plataforma       | YouTube                                                                                               |
| URL              | [https://www.youtube.com/watch?v=bSnPePx1Fz0](https://www.youtube.com/watch?v=bSnPePx1Fz0)            |
| Duración         | `00:07:14`                                                                                            |
| Público objetivo | Docentes, evaluadores, usuarios y visitantes interesados en conocer al equipo responsable de Vitalita |

# Bibliografía

## Contexto del problema y marco normativo

- World Health Organization. (2025). [Ageing and health](https://www.who.int/news-room/fact-sheets/detail/ageing-and-health).
- Instituto Nacional de Estadística e Informática. (2026). [INEI: población del Perú totalizó 34 millones 157 mil 732 habitantes al 2025](https://www.gob.pe/institucion/inei/noticias/1399446-inei-poblacion-del-peru-totalizo-34-millones-157-mil-732-habitantes-al-2025).
- Instituto Nacional de Estadística e Informática. (2025). [Situación de la Población Adulta Mayor: III Trimestre 2025](https://www.inei.gob.pe/media/MenuRecursivo/boletines/situacion-de-la-poblacion-adulta-mayor-iii-trimestre-2025.pdf).
- Congreso de la República del Perú. (2011). [Ley N.° 29733 — Ley de Protección de Datos Personales](https://www.gob.pe/institucion/congreso-de-la-republica/normas-legales/243470-29733).

## Experiencia de usuario y validación

- Gothelf, J., & Seiden, J. (2021). [Lean UX, 3rd Edition](https://www.oreilly.com/library/view/lean-ux-3rd/9781098116293/). O'Reilly Media.
- Nielsen, J. (2024). [10 usability heuristics for user interface design](https://www.nngroup.com/articles/ten-usability-heuristics/). Nielsen Norman Group.
- Association for Computing Machinery. (2018). [ACM Code of Ethics and Professional Conduct](https://www.acm.org/code-of-ethics).

## Arquitectura de software

- Evans, E. (2003). _Domain-Driven Design: Tackling complexity in the heart of software_. Addison-Wesley.
- Vernon, V. (2013). _Implementing Domain-Driven Design_. Addison-Wesley.
- Brown, S. (2026). [C4 model: Diagrams](https://c4model.com/diagrams).
- Mermaid. (2026). [Flowcharts](https://mermaid.js.org/syntax/flowchart.html).
- Mermaid. (2026). [Class diagrams](https://mermaid.js.org/syntax/classDiagram.html).

## Desarrollo del Landing Page y la Web Application

- Vue.js. (2026). [Introduction](https://vuejs.org/guide/introduction.html).
- Vite. (2026). [Building for production](https://vite.dev/guide/build).
- Vue Router. (2026). [Getting started](https://router.vuejs.org/guide/).
- Pinia. (2026). [Introduction](https://pinia.vuejs.org/introduction.html).
- Vue I18n. (2026). [What is Vue I18n?](https://vue-i18n.intlify.dev/guide/introduction.html).
- PrimeVue. (2026). [PrimeVue documentation](https://primevue.org/).
- PrimeFlex. (2026). [PrimeFlex documentation](https://primeflex.org/).
- Axios. (2026). [First steps](https://axios-http.com/docs/intro).
- three.js. (2026). [three.js documentation](https://threejs.org/docs/).
- typicode. (2026). [JSON Server](https://github.com/typicode/json-server).
- Cloudinary. (2026). [Upload API reference](https://cloudinary.com/documentation/image_upload_api_reference).
- Culqi. (2026). [Culqi API 2.0](https://apidocs.culqi.com/).

## Desarrollo del RESTful API

- Microsoft. (2026). [ASP.NET Core documentation](https://learn.microsoft.com/aspnet/core/).
- Microsoft. (2026). [Entity Framework Core](https://learn.microsoft.com/ef/core/).
- Oracle. (2026). [MySQL Connector/NET Developer Guide](https://dev.mysql.com/doc/connector-net/en/).
- PingCAP. (2026). [TiDB Cloud documentation](https://docs.pingcap.com/tidbcloud/).
- Jones, M., Bradley, J., & Sakimura, N. (2015). [_JSON Web Token (JWT)_ (RFC 7519)](https://www.rfc-editor.org/rfc/rfc7519). Internet Engineering Task Force.
- Nottingham, M., & Wilde, E. (2016). [_Problem Details for HTTP APIs_ (RFC 7807)](https://www.rfc-editor.org/rfc/rfc7807). Internet Engineering Task Force.
- OpenAPI Initiative. (2026). [OpenAPI Specification](https://spec.openapis.org/oas/latest.html).
- Scalar. (2026). [Scalar API Reference](https://github.com/scalar/scalar).

## Gestión del proyecto, código fuente y despliegue

- Schwaber, K., & Sutherland, J. (2020). [The Scrum Guide](https://scrumguides.org/scrum-guide.html).
- Driessen, V. (2010). [A successful Git branching model](https://nvie.com/posts/a-successful-git-branching-model/).
- Conventional Commits. (2026). [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).
- GitHub. (2026). [Getting started with GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages).
- Render. (2026). [Static Sites](https://render.com/docs/static-sites).
- Render. (2026). [Web Services](https://render.com/docs/web-services).
- Render. (2026). [Docker on Render](https://render.com/docs/docker).

# Anexos

**Anexo A. Diagramas**

| Diagrama                      | Enlace al diagrama                                                                                                                                     |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Big Picture EventStorming** | [BigPicture EventStorming](https://www.figma.com/board/DfWJZGFyhMG0hINGaz8WWJ/Big-Picture-Event-Storming-%E2%80%94-Vitalita-BC-Corregidos?node-id=0-1) |
| **Class Diagram**             | [Class Diagram](https://github.com/Mobvite/Vitalita-Report/blob/main/assets/images/diagrams/general-class-diagram.png)                                 |
| **Database Diagram**          | [Database Diagram](https://github.com/Mobvite/Vitalita-Report/blob/main/assets/images/diagrams/general-database-diagram.png)                           |

**Anexo B. Enlaces relevantes**

| Título                                    | Enlace                                                                                                   |
| ----------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Organización de GitHub                    | [https://github.com/orgs/Mobvite/repositories](https://github.com/orgs/Mobvite/repositories)             |
| Repositorio de documentación              | [https://github.com/Mobvite/Vitalita-Report](https://github.com/Mobvite/Vitalita-Report)                 |
| Repositorio de la Landing Page            | [https://github.com/Mobvite/langing-page](https://github.com/Mobvite/langing-page)                       |
| Landing Page Desplegada                   | [https://mobvite.github.io/langing-page/](https://mobvite.github.io/langing-page/)                       |
| Repositorio del Frontend                  | [https://github.com/Mobvite/vitalita-frontend](https://github.com/Mobvite/vitalita-frontend)             |
| Frontend Desplegado                       | [https://vitalita-frontend.onrender.com/iam/sign-in](https://vitalita-frontend.onrender.com/iam/sign-in) |
| Repositorio del Backend                   | [https://github.com/Mobvite/vitalita-backend](https://github.com/Mobvite/vitalita-backend)               |
| Backend Desplegado (Scalar Documentation) | [https://vitalita-api.onrender.com/scalar](https://vitalita-api.onrender.com/scalar)                     |
| Documento OpenAPI                         | [https://vitalita-api.onrender.com/openapi/v1.json](https://vitalita-api.onrender.com/openapi/v1.json)   |

_Desde TB2 la documentación se sirve con Scalar; las capturas de Swagger UI se conservan como evidencia del Sprint 3._

**Anexo C. Videos de Exposiciones**

| Video                       | Contenido                                                                                                            | Duración   | Microsoft Stream                                                                                                                                                                                                                                                                                                                                                                              | YouTube                                                       |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| **Video About-the-Product** | Problema, propuesta de valor, recorrido de la cuidadora y del familiar, testimonios de usuarios y planes de Vitalita | `00:02:53` | [Ver en Microsoft Stream](https://upcedupe-my.sharepoint.com/personal/u20231d637_upc_edu_pe/_layouts/15/stream.aspx?id=%2Fpersonal%2Fu20231d637%5Fupc%5Fedu%5Fpe%2FDocuments%2Fupc%2Dpre%2D202620%2D1asi0730%2D8074%2Dmobvite%2Dabout%2Dthe%2Dproduct%2Dsprint%2D3%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2Ec3effbcb%2D681a%2D41fa%2Dbce0%2D85bf7789d3b6) | [Ver en YouTube](https://youtu.be/d3d6P8uDLns)                |
| **Video About-the-Team**    | Presentación del equipo, responsabilidades, aportes y aprendizajes del proyecto                                      | `00:07:14` | Publicado                                                                                                                                                                                                                                                                                                                                                                                     | [Ver en YouTube](https://www.youtube.com/watch?v=bSnPePx1Fz0) |

| Entrega | Título                   | Enlace Stream                                            |
| ------- | ------------------------ | -------------------------------------------------------- |
| AV1     | Exposición AV1 — Mobvite | <!-- Enlace de Microsoft Stream de la exposición AV1 --> |
| TB1     | Exposición TB1 — Mobvite | <!-- Enlace de Microsoft Stream de la exposición TB1 --> |
| AV2     | Exposición AV2 — Mobvite | <!-- Enlace de Microsoft Stream de la exposición AV2 --> |
| TB2     | Exposición TB2 — Mobvite | <!-- Enlace de Microsoft Stream de la exposición TB2 --> |
