import io
import json
from datetime import datetime, date
from dateutil.rrule import rrule, DAILY
from odoo import fields, models, _
from odoo.exceptions import ValidationError
from odoo.tools import date_utils, json_default
try:
    from odoo.tools.misc import xlsxwriter
except ImportError:
    import xlsxwriter

class ReportWizard(models.TransientModel):

    _name="report.wizard"

    _description="Report Wizard"

    name=fields.Many2one("res.partner")

    def print_action(self):

      

       data={
            "form":self.read()[0],
          
        }

       
       return self.env.ref("report.action_report").report_action(self,data=data)
    

    def action_print_xlsx(self):
   
       

        data = {
            # 'start_date':self.start_date,
            # 'end_date':self.end_date,
            'name':self.name,
        }
        print("ok")
            
        return {
                'type': 'ir.actions.report',
                'data': {'model':'report.wizard',
                         'options':json.dumps(data, default=json_default),
                         'output_format':'xlsx',
                         'report_name':'Report',
                         
                         },
                'report_type':'xlsx',
            }
        

    def get_xlsx_report(self,data,response):

            # start_date=data['start_date']

            # end_date=data['end_date']

            # member=data['member']


            # memberships=self.env['members.memberships'].search([
            #     ('start_date','=',start_date),
            #     ('end_date','=',end_date),
            #     ('member','=',member),
            #      ('state','=','active')
            #  ])

            
            # membs=self.env['members.memberships'].search([])

            

            docs = self.env.cr.dictfetchall()
            output = io.BytesIO()
            workbook = xlsxwriter.Workbook(output, {'in_memory': True})
            sheet = workbook.add_worksheet('docs')

            # if start_date and end_date:
            #  start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
            #  end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()
            # sheet.set_column(4, 4, 20)
            # sheet.set_column(5, 5, 20)
            # sheet.set_column(6, 6, 20)
            # sheet.set_column(7, 7, 20)
            # border= workbook.add_format({'border': 1,'font_color':'#FFFFFF','bg_color':'#ff3333','align':'center' ,'font_size':12})

            # borderr=workbook.add_format({'border':1,'align':'center'})
           
            # head = workbook.add_format(
            # {'bold': True, 'font_size': 30, 'align': 'center' })
            
            # date_size = workbook.add_format(
            # {'font_size': 12, 'bold': True, 'align': 'center'})

        

            # sheet.merge_range('C3:K6', 'Membership Report', head)
            # if start_date and end_date:
            #  sheet.merge_range('D8:F9', 'Start Date: ' + data['start_date'], date_size)
            #  sheet.merge_range('G8:I9', 'End Date: ' + data['end_date'], date_size)

            # sheet.write('E13','Sl.No',border)
            # sheet.write('F13','Member',border)
            # sheet.write('G13','Plan',border)
            # sheet.write('H13','Price',border)

            # if start_date and end_date:
            #  row=13
            #  for i, m in enumerate(memberships,start=1):
                 
            #   sheet.write(row,4,i,borderr)
            #   sheet.write(row,5,m.member.name,borderr)
            #   sheet.write(row,6,m.plan.plan_name,borderr)
            #   sheet.write(row,7,m.price,borderr)

            #   row+=1

            # else:

            #  row=13
            #  for i, m in enumerate(membs,start=1):
                 
            #   sheet.write(row,4,i,borderr)
            #   sheet.write(row,5,m.member.name,borderr)
            #   sheet.write(row,6,m.plan.plan_name,borderr)
            #   sheet.write(row,7,m.price,borderr)

            #   row+=1

            workbook.close()
            output.seek(0)
            response.stream.write(output.read())
            output.close()

        
           
        
      
  