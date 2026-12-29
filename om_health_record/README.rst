=============
Health Record
=============

The notes and the allergies of a patient. They are signed, and corrected without losing the old
version.

**Stage: alpha.** The fields can still change, and no upgrade is promised yet. Try it with the
demo data, not with real patients.

Conditions and measurements come next: see PLAN.md, in this folder.

Set it up
=========

*Health > Configuration > Note Templates*: the headings a note starts with, for example for a first
visit. A health manager writes them.

Use it
======

* **Notes:** open the visit and click *Write a Note*. Choose a template if you like, write, *Sign*.
  *Health > Notes* shows the ones you still have to sign.
* **Allergies:** *Add an Allergy*, on the visit or on the patient. The active allergies are at the
  top of every visit and of the patient file. One that nobody signed yet is shown too, marked *not
  signed*.
* *No allergy recorded* means that nothing was written, not that the patient has no allergy.
* Practitioners write notes and allergies. Nurses write allergies and read the notes. Both only for
  the patients in their care. The other roles see none of it.

How an entry works
==================

* **Draft:** an entry can be changed and deleted until it is signed.
* **Signed:** nobody changes or deletes it, also not the code of another app. Its lines neither.
* **Corrected:** a correction is a new draft with the same content and a reason. The signed entry
  counts until the correction is signed. Then it is *replaced*, and stays readable.
* Who opens an entry is written in the access log of the health app.

Good to know
============

* When two patient files are merged, the signed entries move to the file that is kept.
* A correction stays in the file of the same patient.
* A patient file shared by several companies shows the allergies written in all of them.
* This app gives no medical advice. Whoever installs it answers for the laws of their country.

For developers
==============

Inherit the mixin, and point the two links to your own model::

    class OmHealthEyeExam(models.Model):
        _name = 'om.health.eye.exam'
        _description = "Eye Exam"
        _inherit = ['om.health.entry.mixin']

        replaces_id = fields.Many2one('om.health.eye.exam')
        replaced_by_id = fields.Many2one('om.health.eye.exam')

        od_sphere = fields.Float(string="Sphere (Right)")

Give the access rows in ``security/ir.access.csv``: the care roles for the patients in their care,
and the companies. The other roles get none::

    id,name,model_id,group_id/id,operation,domain
    eye_exam_care,Eye exam: in my care,om.health.eye.exam,om_health.group_health_clinical,crud,"[('patient_id', 'any', [('in_my_care', '=', True)])]"
    eye_exam_company,Eye exam: companies,om.health.eye.exam,,crud,"[('company_id', 'in', company_ids)]"

In the form, call ``action_sign`` and ``action_correct`` with two buttons, show the author, the
date and who signed, and make the fields read only when ``state != 'draft'``. Show
``correction_reason`` when ``replaces_id`` is set: it is needed to sign a correction.

Lines, if you need them, inherit ``om.health.entry.line.mixin`` and have a required ``entry_id``.
Set ``copy=True`` on the one2many of the entry, or a correction starts without its lines.

``models/om_health_allergy.py`` and its view are a small, complete example.
