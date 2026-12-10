sub Date2k
{
local ($prefix)=@_;
return join(' ',$query->textfield(-name=>$prefix.' Month',-size=>2,-maxlength=>2),"\n",
			$query->textfield(-name=>$prefix.' Day',-size=>2,-maxlength=>2),"\n",
			$query->textfield(-name=>$prefix.' Year',-size=>4,-maxlength=>4),"\n");
}

sub TimeMilitary
{
local ($prefix)=@_;
return join(' ',$query->textfield(-name=>$prefix.' Hour',-size=>2,-maxlength=>2),"\n",
			$query->textfield(-name=>$prefix.' Minute',-size=>2,-maxlength=>2),"\n");
}

sub ReadConfig
{
local($filespec)=@_;
local($varname,$len);
open(INFILE, $filespec);
while(<INFILE>)
  {
  chop;
  if($len = length $_)
    {
    if (substr($_,0,1) eq '[')
       {
         $varname=substr($_,1,$len-2);
       }
    else
       {	
	 push @$varname,$_;
       }
    }
  }
close(INFILE);
}

1; #Return true
