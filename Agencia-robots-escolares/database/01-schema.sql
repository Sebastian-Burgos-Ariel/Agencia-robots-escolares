CREATE TABLE "Localidad"(
    "id_localidad" INTEGER NOT NULL,
    "id_departamento" INTEGER NOT NULL,
    "nombre" VARCHAR(255) NOT NULL,
    "región" VARCHAR(255) NOT NULL
);
ALTER TABLE
    "Localidad" ADD PRIMARY KEY("id_localidad");
CREATE TABLE "Colegio"(
    "id_colegio" INTEGER NOT NULL,
    "id_localidad" INTEGER NOT NULL,
    "cue" VARCHAR(255) NOT NULL,
    "nombre" VARCHAR(255) NOT NULL,
    "correo" VARCHAR(255) NOT NULL,
    "telefono" VARCHAR(255) NOT NULL,
    "nivel_educativo" VARCHAR(255) NOT NULL,
    "ambito" VARCHAR(255) NOT NULL
);
ALTER TABLE
    "Colegio" ADD PRIMARY KEY("id_colegio");
CREATE TABLE "Departamento"(
    "id_departamento" INTEGER NOT NULL,
    "nombre" VARCHAR(255) NOT NULL
);
ALTER TABLE
    "Departamento" ADD PRIMARY KEY("id_departamento");
CREATE TABLE "capacitacion"(
    "id_capacitacion" INTEGER NOT NULL,
    "fecha" DATE NOT NULL,
    "id_entrega" INTEGER NOT NULL
);
ALTER TABLE
    "capacitacion" ADD PRIMARY KEY("id_capacitacion");
CREATE TABLE "kit"(
    "id_kit" INTEGER NOT NULL,
    "nombre" VARCHAR(255) NOT NULL,
    "alias" VARCHAR(255) NOT NULL,
    "imagen" TEXT NOT NULL,
    "descripcion" VARCHAR(255) NOT NULL
);
ALTER TABLE
    "kit" ADD PRIMARY KEY("id_kit");
CREATE TABLE "Eje_nombre"(
    "id_eje" INTEGER NOT NULL,
    "nombre" VARCHAR(255) NOT NULL
);
ALTER TABLE
    "Eje_nombre" ADD PRIMARY KEY("id_eje");
CREATE TABLE "entrega"(
    "id_entrega" INTEGER NOT NULL,
    "id_kit" INTEGER NOT NULL,
    "estado" VARCHAR(255) NOT NULL,
    "fecha_entrega" DATE NOT NULL,
    "responsable" VARCHAR(255) NOT NULL,
    "id_colegio" INTEGER NOT NULL,
    "id_eje" INTEGER NOT NULL
);
ALTER TABLE
    "entrega" ADD PRIMARY KEY("id_entrega");
ALTER TABLE
    "capacitacion" ADD CONSTRAINT "capacitacion_id_entrega_foreign" FOREIGN KEY("id_entrega") REFERENCES "entrega"("id_entrega");
ALTER TABLE
    "Localidad" ADD CONSTRAINT "localidad_id_departamento_foreign" FOREIGN KEY("id_departamento") REFERENCES "Departamento"("id_departamento");
ALTER TABLE
    "entrega" ADD CONSTRAINT "entrega_id_kit_foreign" FOREIGN KEY("id_kit") REFERENCES "kit"("id_kit");
ALTER TABLE
    "entrega" ADD CONSTRAINT "entrega_id_colegio_foreign" FOREIGN KEY("id_colegio") REFERENCES "Colegio"("id_colegio");
ALTER TABLE
    "Colegio" ADD CONSTRAINT "colegio_id_localidad_foreign" FOREIGN KEY("id_localidad") REFERENCES "Localidad"("id_localidad");
ALTER TABLE
    "entrega" ADD CONSTRAINT "entrega_id_eje_foreign" FOREIGN KEY("id_eje") REFERENCES "Eje_nombre"("id_eje");