class SL_salary():

    ss_employee_contribution = 0.05
    ss_employer_contribution = 0.1
    basic_factor_after_ss_employee_contribution = (1 - ss_employee_contribution)    
    #number_of_nra_thresholds = 5
    threshold_percentages = [0, 0.15, 0.2, 0.25, 0.3]
    tax_threshold_amount = 600 #Before the threshold_percentages[-1] taxable income/\ is taxed in categories of this amount 
    oa_minimum = 600 #Any amount >= this is not  taxable    


    def __init__(self, basic, other_allowances):
        self.basic = basic
        self.other_allowances =  other_allowances

    def employer_ss(self):
        return (self.basic * SL_salary.ss_employer_contribution)
    
    def employee_ss(self):
        return (self.basic * SL_salary.ss_employee_contribution)
    
    def taxable_basic(self):
        return (self.basic * SL_salary.basic_factor_after_ss_employee_contribution)
    
    def taxable_other_allowances(self):
        if self.other_allowances > SL_salary.oa_minimum:
            taxable_oa = self.other_allowances - SL_salary.oa_minimum
            tax_exempt = SL_salary.oa_minimum
        else:
            taxable_oa = 0
            tax_exempt = self.other_allowances

        return ([taxable_oa, tax_exempt]) #returning the taxable and non-taxable part of the other_allowance
    
    def taxable_income(self):
        return(self.taxable_basic() + self.taxable_other_allowances()[0])
    

    #Currently, the SL paye tax system works as such:
        #From the taxable income(after deducting Social security and minimum wage)\
        #  is taxed in equal amount per bunch/category for multiple categories\
        #  (threshold_percentages above) until the last applicable category.

    def paye_aftertax(self):
        paye_accumulated = 0
        takehome_accumulated = 0
        deductions = []
        categories = []
        conditions = []
        #ti = self.taxable_income()
        if self.taxable_income() >= SL_salary.tax_threshold_amount:
            ti = self.taxable_income()
            for category in SL_salary.threshold_percentages:
                if ti <= SL_salary.tax_threshold_amount or category == SL_salary.threshold_percentages[-1]:
                    deduction = ti * category
                    category_takehome = ti - deduction
                    conditions.append('2')
                    paye_accumulated += deduction
                    takehome_accumulated += category_takehome                    
                    break

                else:
                    #category != SL_salary.threshold_percentages[-1] or ti >= SL_salary.tax_threshold_amount:
                    deduction = SL_salary.tax_threshold_amount * category
                    #paye_accumulated += deduction
                    category_takehome = SL_salary.tax_threshold_amount - deduction
                    #takehome_accumulated += category_takehome
                    ti = ti - SL_salary.tax_threshold_amount
                    conditions.append('1')
                    paye_accumulated += deduction
                    takehome_accumulated += category_takehome                                  

                # else:
                #     deduction = ti * category
                #     category_takehome = ti - deduction
                    

                    deductions.append(deduction)
                    categories.append(category)

                # paye_accumulated += deduction
                # takehome_accumulated += category_takehome

            #return([deductions, categories,ti, self.taxable_income(), conditions])

            return [round(num, 2) for num in[(takehome_accumulated + self.taxable_other_allowances()[1]), paye_accumulated]]
        else:
            return ([(self.taxable_income() + self.taxable_other_allowances()[1]), 0]) # [income, tax]
        



    # def paye(self):
    #     pass


# salary = SL_salary(10500, 4725)

# print(salary.taxable_other_allowances())
# print(salary.taxable_basic())
# print(salary.taxable_income())nc
# print(salary.paye_aftertax())


    

    

# paye = function(basic, other_allowances){
  
  
#   basic_after_ss = basic*ss_after_employee_contribution
#   employee_contribution = basic*ss_employee_contribution
#   employer_contribution = basic*employer_contribution
  
#   if(other_allowances > oa_minimum){
#     oa_after_minimum_oa = other_allowances - oa_minimum
#     tax_exempt = oa_minimum
#   } else {
#     oa_after_minimum_oa = 0
#     tax_exempt = other_allowances
#   }
#   ti = basic_after_ss + oa_after_minimum_oa
#   taxable_income = ti
#   applicable_levels = ceiling(ti / tax_threshold_amount)
#   if(applicable_levels > length(threshold_percentages)){
#     applicable_level_thresholds = threshold_percentages
#   } else{
#     applicable_level_thresholds = threshold_percentages[1:applicable_levels]
#   }
  
#   income_set = 0
#   tax_set = 0
#   step_flag = 0
#   for(step in applicable_level_thresholds){
#     step_flag = step_flag + 1
    
#     if(step_flag == length(applicable_level_thresholds)){
#       income = ti*(1-step)
#       tax = ti*step
#       income_set = income_set + income
#       tax_set = tax_set + tax
#     } else {
#       income = tax_threshold_amount*(1-step)
#       tax = tax_threshold_amount*step
#       ti = ti - tax_threshold_amount
#       income_set = income_set + income
#       tax_set = tax_set + tax
#     } 

#   }
#   gross_income = basic + other_allowances
#   take_home = income_set + tax_exempt
  
#   #tax_set
#   return(round(data.frame(basic,
#                     other_allowances,
#                     employee_contribution,
#                     take_home,
#                     tax_set,
#                     taxable_income,
#                     employer_contribution
#                     ), 2)
#          )
# }
# basic_salary = 2050
# other_allowance = 867
