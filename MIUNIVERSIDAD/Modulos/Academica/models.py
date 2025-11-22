from django.db import models

# Create your models here.

class Carrera(models.Model):
    codigo = models.CharField(max_length=3, primary_key=True)
    nombre = models.CharField(max_length=50)
    duracion = models.PositiveSmallIntegerField(default=5)

    def __str__(self):
        txt = "{0} (Duracion: {1} años))"
        return txt.format(self.nombre, self.duracion)
class Estudiante(models.Model): 
    dui = models.CharField(max_length=9, primary_key=True)
    apellidoPaterno = models.CharField(max_length=35)
    apellidoMaterno = models.CharField(max_length=35)
    nombres = models.CharField(max_length=35)
    fechaNacimiento = models.DateField()
    sexos = [
        ('F', 'femenino'),
        ('M', 'Masculino')
           ]
    sexo = models.CharField(max_length=1, choices=sexos, default='F')
    carrera = models.ForeignKey(Carrera, null=False, blank=False, on_delete=models.CASCADE)
    vigencia=models.BooleanField(default=True)

    def nombreCompleto(self):
        txt = " {0}, {1}, {2}"
        return txt.format(self.apellidoPaterno, self.apellidoMaterno, self.nombres)

    def __str__(self):
        txt = "{0} / Carrera: {1} / {2}"
        if self.vigencia:
            estadoEstudiante = "VIGENTE"
        else:
            estadoEstudiante = "DE BAJA"
        return txt.format(self.nombreCompleto(), self.carrera, estadoEstudiante)
class Curso(models.Model):
    codigo = models.CharField(max_length=6, primary_key=True)
    nombre = models.CharField(max_length=30)
    creditos = models.PositiveSmallIntegerField()
    docente = models.CharField(max_length=100)

    def __str__(self):
        txt = "{0} ({1}) /Docente: {2}"
        return txt.format(self.nombre, self.codigo, self.docente)
    
class Matricula(models.Model):
    id = models.AutoField(primary_key=True)
    Estudiante = models.ForeignKey(Estudiante, null=False, blank=False, on_delete=models.CASCADE)
    Curso = models.ForeignKey(Curso, null=False, blank=False, on_delete=models.CASCADE)
    fechaMatricula= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        txt = "{0} matriculad{1} en el Curso {2} / Fecha: {3}"
        if self.Estudiante.sexo== "f":
            letrasexo= "a"
        else:
            letrasexo= "o"
        fecMat = self.fechaMatricula.strftime("%d/%m/%Y %H:%M:%S")
        return txt.format(self.Estudiante.nombreCompleto(), letrasexo, self.Curso, fecMat)

