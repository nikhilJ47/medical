=============
Health Record
=============

The base of the clinical entries: what a practitioner writes about a patient, signs, and corrects
without losing the old version.

**Stage: alpha.** The fields can still change, and no upgrade is promised yet. Try it with the
demo data, not with real patients.

This version has no screen. It gives other apps a signed entry to build on. Conditions, allergies,
measurements and notes come next: see PLAN.md, in this folder.

What it does
============

* **Draft:** an entry can be changed and deleted until it is signed.
* **Signed:** nobody changes or deletes it, also not the code of another app. Its lines neither.
* **Corrected:** a correction is a new draft with the same content and a reason. The signed entry
  counts until the correction is signed. Then it is *replaced*, and stays readable.
* Who opens an entry is written in the access log of the health app.

Good to know
============

* When two patient files are merged, the signed entries move to the file that is kept.
* A correction stays in the file of the same patient.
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

``tests/common.py`` is a small, complete example.
